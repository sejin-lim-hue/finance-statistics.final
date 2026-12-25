# 파일 목록

| 파일 | 한 행의 의미 | 행 수 | 열 수 |
|---|---|---:|---:|
| fq1_annual_finance.csv | 기업×회계연도, 연간 실적 원천 요약 | 21 | 15 |
| fq1_company_results.csv | 기업별 이익률 및 기본 기간 수익률 | 7 | 10 |
| fq1_enddate_sensitivity.csv | 종료일별 상관계수 | 76 | 3 |
| fq1_leave_one_out.csv | 제외 기업×지표 | 14 | 13 |
| fq1_margin_audit.csv | 기업×회계연도, 표시 이익률과 재계산 대조 | 21 | 6 |
| fq1_personal_prices.csv | 기업×관측일, HTML 내장 종가 | 791 | 4 |
| fq1_price_audit.csv | 기업별 두 자료의 가격·수익률 대조 | 7 | 9 |
| fq1_public_prices.csv | 기업×관측일, 공개 종가 검증용 | 2239 | 4 |
| fq1_summary.csv | 분석 시나리오×수익성 지표 | 17 | 12 |

## 열 이름

- `fq1_annual_finance.csv`: code, name, period_end, frequency, is_estimate, revenue_100m_krw, operating_profit_100m_krw, operating_margin_pct, roe_pct, debt_ratio_pct, pbr_year_end_reported, source_url, retrieved_date, availability_date, quality_note

- `fq1_company_results.csv`: code, name, m23, m24, m25, delta, delta_prior, start_close, end_close, ret_pct

- `fq1_enddate_sensitivity.csv`: end_date, level_pearson, change_pearson

- `fq1_leave_one_out.csv`: excluded_code, excluded_name, metric, n, pearson, spearman, permutation_p, median_cut, high_n, low_n, high_mean, low_mean, spread

- `fq1_margin_audit.csv`: code, name, period_end, operating_margin_pct, calc_margin, gap_pp

- `fq1_personal_prices.csv`: code, name, date, close

- `fq1_price_audit.csv`: code, name, start_close_personal, end_close_personal, ret_pct_personal, start_close_public_raw, end_close_public_raw, ret_pct_public_raw, ret_pct_public_adjusted

- `fq1_public_prices.csv`: code, public_name, date, raw_close

- `fq1_summary.csv`: scenario, metric, n, pearson, spearman, permutation_p, median_cut, high_n, low_n, high_mean, low_mean, spread
