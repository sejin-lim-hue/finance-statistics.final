# Q1: Re-extract market capitalization from the two original archive dates.
# Original HTML and existing parquet caches are read-only.
# Run on the school RStudio Server. Output: derived CSV only.

root <- Sys.getenv("STOCK_HTML_ROOT", unset = "/mnt/data/stock")
cache <- Sys.getenv("STOCK_CACHE_DIR", unset = path.expand("~/stock_cache"))
outdir <- Sys.getenv("STOCK_OUTPUT_DIR", unset = path.expand("~/stock_project"))
dates <- c("2024-03-27", "2026-09-02")
stopifnot(requireNamespace("xml2", quietly = TRUE),
          requireNamespace("arrow", quietly = TRUE))
dir.create(outdir, recursive = TRUE, showWarnings = FALSE)

normalize_cap <- function(x) {
  if (length(x) != 1L || is.na(x)) return(NA_character_)
  gsub("[[:space:],]", "", gsub("\u00a0|\u202f", "", x))
}

# Return units of 100 million KRW. Accept a missing final unit only
# when the surrounding HTML identifies it as eok (100 million KRW).
parse_cap <- function(raw, parent = "") {
  s <- normalize_cap(raw)
  p <- normalize_cap(parent)
  if (is.na(s) || !nzchar(s)) return(NA_real_)
  num <- "[0-9]+(?:\\.[0-9]+)?"
  get_parts <- function(pattern) regmatches(s, regexec(pattern, s, perl = TRUE))[[1L]]
  m <- get_parts(paste0("^(", num, ")조(?:(", num, ")(억(?:원)?)?)?(?:원)?$"))
  if (length(m)) {
    jo <- as.numeric(m[2L])
    if (!nzchar(m[3L])) return(jo * 10000)
    if (nzchar(m[4L]) || (!is.na(p) && grepl(paste0(s, "억"), p, fixed = TRUE))) {
      return(jo * 10000 + as.numeric(m[3L]))
    }
    return(NA_real_)
  }
  m <- get_parts(paste0("^(", num, ")억(?:원)?$"))
  if (length(m)) return(as.numeric(m[2L]))
  m <- get_parts(paste0("^(", num, ")원$"))
  if (length(m)) return(as.numeric(m[2L]) / 1e8)
  m <- get_parts(paste0("^(", num, ")$"))
  if (length(m) && !is.na(p) && grepl(paste0(s, "억"), p, fixed = TRUE)) {
    return(as.numeric(m[2L]))
  }
  NA_real_
}

# Check core cases before reading archive files.
stopifnot(parse_cap("1조 9,000억") == 19000,
          parse_cap("1조 9,000", "시가총액 1조 9,000억원") == 19000,
          parse_cap("4,500", "시가총액 4,500억원") == 4500,
          parse_cap("4,500억원") == 4500,
          parse_cap("1조") == 10000,
          is.na(parse_cap("4,500")))

read_cap <- function(path) {
  raw <- parent <- NA_character_
  err <- NA_character_
  cap <- tryCatch({
    if (!file.exists(path)) stop("html_missing")
    doc <- xml2::read_html(path)
    node <- xml2::xml_find_first(doc, "//*[@id='_market_sum']")
    if (inherits(node, "xml_missing")) stop("market_sum_missing")
    raw <- xml2::xml_text(node, trim = TRUE)
    parent <- xml2::xml_text(xml2::xml_parent(node), trim = TRUE)
    v <- parse_cap(raw, parent)
    if (is.na(v)) err <- "unit_or_value_unrecognized"
    v
  }, error = function(e) {
    err <<- conditionMessage(e)
    NA_real_
  })
  data.frame(mktcap_raw = raw, mktcap_context = parent,
             mktcap_new_100mn = cap, cap_error = err,
             stringsAsFactors = FALSE)
}

result <- lapply(dates, function(day) {
  cat("Processing", day, "\n")
  d <- as.data.frame(arrow::read_parquet(file.path(cache, paste0(day, ".parquet"))))
  stopifnot(all(c("code", "name", "sector", "market", "mktcap_100mn") %in% names(d)))
  paths <- file.path(root, day, paste0(as.character(d$code), ".html"))
  cat("Cache rows:", nrow(d), "; raw HTML count:",
      length(list.files(file.path(root, day), pattern = "\\.html$")), "\n")
  vals <- lapply(seq_along(paths), function(i) {
    if (i %% 500L == 0L) cat(i, "/", length(paths), "\n")
    read_cap(paths[i])
  })
  a <- do.call(rbind, vals)
  old <- as.numeric(d$mktcap_100mn)
  data.frame(date = day, code = sub(".*_", "", as.character(d$code)),
             archive_code = as.character(d$code), name = d$name, sector = d$sector,
             market = d$market, close = d$close, mktcap_old_100mn = old,
             a, stringsAsFactors = FALSE)
})
all_data <- do.call(rbind, result)
path <- file.path(outdir, "q1_endpoint_mktcap_audit.csv")
# UTF-8 with BOM for Excel and GitHub interoperability.
tmp <- tempfile(fileext = ".csv")
write.csv(all_data, tmp, row.names = FALSE, na = "", fileEncoding = "UTF-8")
con <- file(path, "wb")
writeBin(as.raw(c(0xEF, 0xBB, 0xBF)), con)
writeBin(readBin(tmp, "raw", n = file.info(tmp)$size), con)
close(con)
unlink(tmp)
for (day in dates) {
  d <- all_data[all_data$date == day, ]
  ok <- is.finite(d$mktcap_new_100mn) & d$mktcap_new_100mn > 0
  old_ok <- is.finite(d$mktcap_old_100mn) & d$mktcap_old_100mn > 0
  cat("\n", day, " rows=", nrow(d), " old_valid=", sum(old_ok),
      " new_valid=", sum(ok), " recovered=", sum(ok & !old_ok),
      " changed=", sum(ok & old_ok & abs(d$mktcap_new_100mn - d$mktcap_old_100mn) > 1e-7), "\n", sep = "")
  print(head(d[!is.na(d$cap_error), c("code", "mktcap_raw", "cap_error")], 5))
}
cat("\nSaved:", path, "\n")
