# Q4 파일 명세

| 파일 | 행 수 | 한 행의 의미 |
|---|---:|---|
| `q4_audit.csv` | 1 | 자료 처리 요약 |
| `q4_coverage.csv` | 310 | 관측 날짜 |
| `q4_daily_counts.csv` | 1,487 | 날짜×시장×군 |
| `q4_direction_summary.csv` | 18 | 수익 기간×군×당일 가격방향 |
| `q4_excluded_codes.csv` | 62 | 제외 종목 코드 |
| `q4_kospi_input.csv` | 660 | 코스피 지수 날짜 |
| `q4_low_volume_summary.csv` | 9 | 수익 기간×거래량 집단 |
| `q4_market_summary.csv` | 18 | 수익 기간×군×시장 |
| `q4_matched_daily.csv` | 2,229 | 날짜×시장×수익 기간 |
| `q4_matched_summary.csv` | 3 | 수익 기간 |
| `q4_sensitivity.csv` | 39 | 설정×수익 기간 |
| `q4_summary.csv` | 6 | 수익 기간×군 |

## 열 목록

- `q4_audit.csv`: `input_sha256`, `csv_sha256`, `raw_rows`, `raw_codes`, `raw_dates`, `raw_start`, `raw_end`, `raw_zero_volume`, `period_rows`, `period_codes`, `period_dates`, `excluded_name_codes`, `excluded_rows`, `clean_rows`, `clean_codes`, `clean_zero_volume`, `clean_extreme_returns`, `kospi_matching_dates`, `eligible`, `repeated_excluded`, `events`, `controls`, `analysis_codes`, `event_dates`, `event_start`, `event_end`, `spike_codes`
- `q4_coverage.csv`: `date`, `n_stocks`, `zero_volume`, `kospi_available`
- `q4_daily_counts.csv`: `date`, `market`, `group`, `n`
- `q4_direction_summary.csv`: `horizon`, `group`, `n`, `stocks`, `mean`, `median`, `positive_pct`, `abs_mean`, `q05`, `q95`, `kospi_n`, `kospi_excess_mean`, `kospi_excess_median`, `direction`
- `q4_excluded_codes.csv`: `code`
- `q4_kospi_input.csv`: `date`, `close`, `kospi_return`
- `q4_low_volume_summary.csv`: `horizon`, `group`, `n`, `stocks`, `mean`, `median`, `positive_pct`, `abs_mean`, `q05`, `q95`, `kospi_n`, `kospi_excess_mean`, `kospi_excess_median`
- `q4_market_summary.csv`: `horizon`, `group`, `n`, `stocks`, `mean`, `median`, `positive_pct`, `abs_mean`, `q05`, `q95`, `kospi_n`, `kospi_excess_mean`, `kospi_excess_median`, `market`
- `q4_matched_daily.csv`: `date`, `market`, `normal`, `spike`, `spread`, `horizon`
- `q4_matched_summary.csv`: `horizon`, `matched_dates`, `matched_date_market_cells`, `mean_spread`, `median_spread`, `positive_day_pct`
- `q4_sensitivity.csv`: `config`, `k`, `c`, `method`, `first_only`, `exclude_extreme_path`, `include_konex`, `horizon`, `events`, `controls`, `spike_mean`, `normal_mean`, `mean_spread`, `spike_median`, `normal_median`, `median_spread`, `matched_spread`, `spike_abs_mean`, `normal_abs_mean`
- `q4_summary.csv`: `horizon`, `group`, `n`, `stocks`, `mean`, `median`, `positive_pct`, `abs_mean`, `q05`, `q95`, `kospi_n`, `kospi_excess_mean`, `kospi_excess_median`
