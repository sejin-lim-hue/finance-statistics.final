# 데이터 파일 목록

모든 파일은 UTF-8 BOM CSV. 입력 세 개를 이용해 나머지를 생성한다. 빈 값은 해당 집단이 없거나 계산 불가임을 의미한다.

| 파일 | 역할 | 한 행 | 행 수 | 열 수 |
|---|---|---|---:|---:|
| fq5_annual_input.csv | 입력 | 기업×연도 | 21 | 15 |
| fq5_company_results.csv | 결과 | 기업 | 7 | 14 |
| fq5_pbr_change_correlation.csv | 결과 | 기본 상관·검정 요약 | 1 | 5 |
| fq5_prices_input.csv | 입력 | 기업×관측일 | 791 | 4 |
| fq5_recent_pbr_input.csv | 입력 | 종목×수집일 | 340 | 4 |
| fq5_recent_summary.csv | 결과 | 표본 범위×PBR 기준 | 6 | 10 |
| fq5_return_correlations.csv | 결과 | PBR 기준×종료일×표본 | 14 | 6 |
| fq5_return_groups.csv | 결과 | PBR 기준×종료일×집단 | 42 | 6 |
| fq5_roe_transition_groups.csv | 결과 | 연도쌍×PBR 기준×ROE군 | 18 | 10 |
| fq5_transitions.csv | 결과 | 시작·종료 연도×PBR 기준 | 9 | 10 |

## 열 목록

**fq5_annual_input.csv**

`code`, `name`, `period_end`, `frequency`, `is_estimate`, `revenue_100m_krw`, `operating_profit_100m_krw`, `operating_margin_pct`, `roe_pct`, `debt_ratio_pct`, `pbr_year_end_reported`, `source_url`, `retrieved_date`, `availability_date`, `quality_note`

**fq5_company_results.csv**

`code`, `pbr_2023`, `pbr_2024`, `pbr_2025`, `roe_2023`, `roe_2024`, `roe_2025`, `name`, `return_2026-09-02`, `return_2026-10-16`, `pbr_change_24_25`, `low_2024`, `resolved_2025`, `low_2025`

**fq5_pbr_change_correlation.csv**

`n`, `pearson`, `spearman`, `permutation_p`, `permutations`

**fq5_prices_input.csv**

`code`, `name`, `date`, `close`

**fq5_recent_pbr_input.csv**

`date`, `code`, `name`, `pbr`

**fq5_recent_summary.csv**

`scope`, `first`, `last`, `observations`, `n`, `threshold`, `start_low`, `end_low`, `resolved`, `ever_crossed`

**fq5_return_correlations.csv**

`threshold`, `end`, `group`, `n`, `pearson`, `spearman`

**fq5_return_groups.csv**

`threshold`, `end`, `group`, `n`, `mean_return`, `median_return`

**fq5_roe_transition_groups.csv**

`start`, `end`, `threshold`, `roe_rule`, `roe_cut`, `group`, `n`, `resolved`, `resolution_pct`, `mean_pbr_change`

**fq5_transitions.csv**

`start`, `end`, `threshold`, `n`, `start_low`, `end_low`, `persist`, `resolved`, `new_low`, `resolution_pct`
