# CSV 목록

## `fq4_company_results.csv`
- 행 수: 7; 단위: 기업
- 열: code, name, debt_ratio_pct, sd_crash, sd_normal, sd_diff, sd_ratio, mean_crash, mean_normal, abs_crash, abs_normal, sd_all, group

## `fq4_coverage.csv`
- 행 수: 7; 단위: 기업
- 열: code, calendar_days, valid_returns, excluded_returns

## `fq4_daily_panel.csv`
- 행 수: 88; 단위: 공통 유효 날짜
- 열: date, 000040, 000270, 001390, 003620, 005380, 381970, 900140, market, signal, regime

## `fq4_finance_input.csv`
- 행 수: 21; 단위: 기업×연도
- 열: code, name, period_end, frequency, is_estimate, revenue_100m_krw, operating_profit_100m_krw, operating_margin_pct, roe_pct, debt_ratio_pct, pbr_year_end_reported, source_url, retrieved_date, availability_date, quality_note

## `fq4_kospi_input.csv`
- 행 수: 311; 단위: 날짜
- 열: date, close, kospi_return

## `fq4_leave_one_out.csv`
- 행 수: 7; 단위: 제외 기업
- 열: excluded_code, start, year, q, cut, normal, returns, excluded, regime, n, days, crash_days, normal_days, high_n, low_n, r_sd_crash, rho_sd_crash, high_sd_crash, low_sd_crash, r_sd_normal, rho_sd_normal, high_sd_normal, low_sd_normal, r_sd_diff, rho_sd_diff, high_sd_diff, low_sd_diff, r_sd_ratio, rho_sd_ratio, high_sd_ratio, low_sd_ratio, r_mean_crash, rho_mean_crash, high_mean_crash, low_mean_crash, r_abs_crash, rho_abs_crash, high_abs_crash, low_abs_crash, r_sd_all, rho_sd_all, high_sd_all, low_sd_all

## `fq4_permutation.csv`
- 행 수: 4; 단위: 검정 지표
- 열: metric, r, p, n_permutations

## `fq4_prices_input.csv`
- 행 수: 2,162; 단위: 기업×날짜
- 열: code, name_ko, market, date, close_krw, volume

## `fq4_sensitivity.csv`
- 행 수: 10; 단위: 분석 정의 조합
- 열: scenario, start, year, q, cut, normal, returns, excluded, regime, n, days, crash_days, normal_days, high_n, low_n, r_sd_crash, rho_sd_crash, high_sd_crash, low_sd_crash, r_sd_normal, rho_sd_normal, high_sd_normal, low_sd_normal, r_sd_diff, rho_sd_diff, high_sd_diff, low_sd_diff, r_sd_ratio, rho_sd_ratio, high_sd_ratio, low_sd_ratio, r_mean_crash, rho_mean_crash, high_mean_crash, low_mean_crash, r_abs_crash, rho_abs_crash, high_abs_crash, low_abs_crash, r_sd_all, rho_sd_all, high_sd_all, low_sd_all
