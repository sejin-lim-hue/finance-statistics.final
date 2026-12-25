# 분석 파일 명세

모든 파일은 `data/processed/`에 위치한다. 한 행의 단위는 파일명 및 열 구조에 따라 구분하였다. CSV의 헤더는 아래에 원문으로 기록한다.

| 파일 | 행 수 | 관측 단위 |
|---|---:|---|
| [fq1_annual_finance.csv](../data/processed/fq1_annual_finance.csv) | 21 | 기업×회계기간 또는 추정 기록 |
| [fq1_company_results.csv](../data/processed/fq1_company_results.csv) | 7 | 종목 또는 기업별 결과 |
| [fq1_enddate_sensitivity.csv](../data/processed/fq1_enddate_sensitivity.csv) | 76 | 파일별 집계·비교 단위 |
| [fq1_leave_one_out.csv](../data/processed/fq1_leave_one_out.csv) | 14 | 파일별 집계·비교 단위 |
| [fq1_margin_audit.csv](../data/processed/fq1_margin_audit.csv) | 21 | 기업×회계기간 또는 추정 기록 |
| [fq1_personal_prices.csv](../data/processed/fq1_personal_prices.csv) | 791 | 날짜×종목 |
| [fq1_price_audit.csv](../data/processed/fq1_price_audit.csv) | 7 | 종목 또는 기업별 결과 |
| [fq1_public_prices.csv](../data/processed/fq1_public_prices.csv) | 2,239 | 날짜×종목 |
| [fq1_summary.csv](../data/processed/fq1_summary.csv) | 17 | 파일별 집계·비교 단위 |
| [fq2_coverage.csv](../data/processed/fq2_coverage.csv) | 11 | 파일별 집계·비교 단위 |
| [fq2_event_paths.csv](../data/processed/fq2_event_paths.csv) | 210 | 날짜×종목 |
| [fq2_event_results.csv](../data/processed/fq2_event_results.csv) | 10 | 파일별 집계·비교 단위 |
| [fq2_events_input.csv](../data/processed/fq2_events_input.csv) | 11 | 기업×회계기간 또는 추정 기록 |
| [fq2_kospi_input.csv](../data/processed/fq2_kospi_input.csv) | 105 | 날짜 또는 날짜별 집계 |
| [fq2_leave_one_firm_out.csv](../data/processed/fq2_leave_one_firm_out.csv) | 7 | 파일별 집계·비교 단위 |
| [fq2_mean_path.csv](../data/processed/fq2_mean_path.csv) | 21 | 파일별 집계·비교 단위 |
| [fq2_prices_input.csv](../data/processed/fq2_prices_input.csv) | 735 | 날짜×종목 |
| [fq2_sensitivity.csv](../data/processed/fq2_sensitivity.csv) | 6 | 파일별 집계·비교 단위 |
| [fq3_all_errors.csv](../data/processed/fq3_all_errors.csv) | 16 | 기업×회계기간 또는 추정 기록 |
| [fq3_forecasts_input.csv](../data/processed/fq3_forecasts_input.csv) | 16 | 기업×회계기간 또는 추정 기록 |
| [fq3_latest.csv](../data/processed/fq3_latest.csv) | 6 | 기업×회계기간 또는 추정 기록 |
| [fq3_revision_pairs.csv](../data/processed/fq3_revision_pairs.csv) | 4 | 기업×회계기간 또는 추정 기록 |
| [fq3_sensitivity.csv](../data/processed/fq3_sensitivity.csv) | 7 | 파일별 집계·비교 단위 |
| [fq4_company_results.csv](../data/processed/fq4_company_results.csv) | 7 | 종목 또는 기업별 결과 |
| [fq4_coverage.csv](../data/processed/fq4_coverage.csv) | 7 | 종목 또는 기업별 결과 |
| [fq4_daily_panel.csv](../data/processed/fq4_daily_panel.csv) | 88 | 날짜 또는 날짜별 집계 |
| [fq4_finance_input.csv](../data/processed/fq4_finance_input.csv) | 21 | 기업×회계기간 또는 추정 기록 |
| [fq4_kospi_input.csv](../data/processed/fq4_kospi_input.csv) | 311 | 날짜 또는 날짜별 집계 |
| [fq4_leave_one_out.csv](../data/processed/fq4_leave_one_out.csv) | 7 | 파일별 집계·비교 단위 |
| [fq4_permutation.csv](../data/processed/fq4_permutation.csv) | 4 | 파일별 집계·비교 단위 |
| [fq4_prices_input.csv](../data/processed/fq4_prices_input.csv) | 2,162 | 날짜×종목 |
| [fq4_sensitivity.csv](../data/processed/fq4_sensitivity.csv) | 10 | 파일별 집계·비교 단위 |
| [fq5_annual_input.csv](../data/processed/fq5_annual_input.csv) | 21 | 기업×회계기간 또는 추정 기록 |
| [fq5_company_results.csv](../data/processed/fq5_company_results.csv) | 7 | 종목 또는 기업별 결과 |
| [fq5_pbr_change_correlation.csv](../data/processed/fq5_pbr_change_correlation.csv) | 1 | 파일별 집계·비교 단위 |
| [fq5_prices_input.csv](../data/processed/fq5_prices_input.csv) | 791 | 날짜×종목 |
| [fq5_recent_pbr_input.csv](../data/processed/fq5_recent_pbr_input.csv) | 340 | 날짜×종목 |
| [fq5_recent_summary.csv](../data/processed/fq5_recent_summary.csv) | 6 | 파일별 집계·비교 단위 |
| [fq5_return_correlations.csv](../data/processed/fq5_return_correlations.csv) | 14 | 파일별 집계·비교 단위 |
| [fq5_return_groups.csv](../data/processed/fq5_return_groups.csv) | 42 | 파일별 집계·비교 단위 |
| [fq5_roe_transition_groups.csv](../data/processed/fq5_roe_transition_groups.csv) | 18 | 파일별 집계·비교 단위 |
| [fq5_transitions.csv](../data/processed/fq5_transitions.csv) | 9 | 파일별 집계·비교 단위 |
| [q1_audit_summary.csv](../data/processed/q1_audit_summary.csv) | 2 | 날짜 또는 날짜별 집계 |
| [q1_baseline.csv](../data/processed/q1_baseline.csv) | 2 | 파일별 집계·비교 단위 |
| [q1_classification_sensitivity.csv](../data/processed/q1_classification_sensitivity.csv) | 73 | 업종별 결과 |
| [q1_common_ranks.csv](../data/processed/q1_common_ranks.csv) | 891 | 종목 또는 기업별 결과 |
| [q1_endpoint_mktcap_audit.csv](../data/processed/q1_endpoint_mktcap_audit.csv) | 5,254 | 날짜×종목 |
| [q1_sector_mobility.csv](../data/processed/q1_sector_mobility.csv) | 72 | 파일별 집계·비교 단위 |
| [q1_sector_sensitivity.csv](../data/processed/q1_sector_sensitivity.csv) | 78 | 업종별 결과 |
| [q1_stock_ranks.csv](../data/processed/q1_stock_ranks.csv) | 2,699 | 종목 또는 기업별 결과 |
| [q1_top30.csv](../data/processed/q1_top30.csv) | 40 | 종목 또는 기업별 결과 |
| [q2_contributions.csv](../data/processed/q2_contributions.csv) | 78 | 업종별 결과 |
| [q2_daily_contributions.csv](../data/processed/q2_daily_contributions.csv) | 46,032 | 날짜×업종 |
| [q2_daily_dispersion.csv](../data/processed/q2_daily_dispersion.csv) | 591 | 날짜 또는 날짜별 집계 |
| [q2_kospi_input.csv](../data/processed/q2_kospi_input.csv) | 660 | 날짜 또는 날짜별 집계 |
| [q2_market_groups.csv](../data/processed/q2_market_groups.csv) | 2 | 파일별 집계·비교 단위 |
| [q2_market_matched.csv](../data/processed/q2_market_matched.csv) | 550 | 날짜 또는 날짜별 집계 |
| [q2_market_regression.csv](../data/processed/q2_market_regression.csv) | 4 | 업종별 결과 |
| [q2_market_unmatched.csv](../data/processed/q2_market_unmatched.csv) | 41 | 날짜 또는 날짜별 집계 |
| [q2_peak_drivers.csv](../data/processed/q2_peak_drivers.csv) | 385 | 날짜×업종 |
| [q2_sector_input.csv.gz](../data/processed/q2_sector_input.csv.gz) | 46,034 | 날짜×업종 |
| [q2_sector_summary.csv](../data/processed/q2_sector_summary.csv) | 78 | 업종별 결과 |
| [q2_sensitivity.csv](../data/processed/q2_sensitivity.csv) | 5 | 파일별 집계·비교 단위 |
| [q2_sensitivity_sectors.csv](../data/processed/q2_sensitivity_sectors.csv) | 377 | 업종별 결과 |
| [q2_yearly.csv](../data/processed/q2_yearly.csv) | 3 | 파일별 집계·비교 단위 |
| [q3_coverage.csv](../data/processed/q3_coverage.csv) | 78 | 업종별 결과 |
| [q3_group_market_pairs.csv](../data/processed/q3_group_market_pairs.csv) | 284 | 업종별 결과 |
| [q3_group_pairs.csv](../data/processed/q3_group_pairs.csv) | 9,940 | 파일별 집계·비교 단위 |
| [q3_groups.csv](../data/processed/q3_groups.csv) | 12 | 파일별 집계·비교 단위 |
| [q3_kospi_input.csv](../data/processed/q3_kospi_input.csv) | 660 | 날짜 또는 날짜별 집계 |
| [q3_pairs.csv](../data/processed/q3_pairs.csv) | 2,485 | 파일별 집계·비교 단위 |
| [q3_panel.csv](../data/processed/q3_panel.csv) | 550 | 날짜 또는 날짜별 집계 |
| [q3_peak_influence.csv](../data/processed/q3_peak_influence.csv) | 60 | 날짜 또는 날짜별 집계 |
| [q3_rolling.csv](../data/processed/q3_rolling.csv) | 2,886 | 날짜 또는 날짜별 집계 |
| [q3_rolling_summary.csv](../data/processed/q3_rolling_summary.csv) | 6 | 파일별 집계·비교 단위 |
| [q3_sector_input.csv.gz](../data/processed/q3_sector_input.csv.gz) | 46,034 | 날짜×업종 |
| [q3_sectors.csv](../data/processed/q3_sectors.csv) | 71 | 업종별 결과 |
| [q3_sensitivity.csv](../data/processed/q3_sensitivity.csv) | 5 | 파일별 집계·비교 단위 |
| [q3_yearly.csv](../data/processed/q3_yearly.csv) | 3 | 파일별 집계·비교 단위 |
| [q4_audit.csv](../data/processed/q4_audit.csv) | 1 | 파일별 집계·비교 단위 |
| [q4_coverage.csv](../data/processed/q4_coverage.csv) | 310 | 날짜 또는 날짜별 집계 |
| [q4_daily_counts.csv](../data/processed/q4_daily_counts.csv) | 1,487 | 날짜 또는 날짜별 집계 |
| [q4_direction_summary.csv](../data/processed/q4_direction_summary.csv) | 18 | 파일별 집계·비교 단위 |
| [q4_excluded_codes.csv](../data/processed/q4_excluded_codes.csv) | 62 | 종목 또는 기업별 결과 |
| [q4_kospi_input.csv](../data/processed/q4_kospi_input.csv) | 660 | 날짜 또는 날짜별 집계 |
| [q4_low_volume_summary.csv](../data/processed/q4_low_volume_summary.csv) | 9 | 파일별 집계·비교 단위 |
| [q4_market_summary.csv](../data/processed/q4_market_summary.csv) | 18 | 파일별 집계·비교 단위 |
| [q4_matched_daily.csv](../data/processed/q4_matched_daily.csv) | 2,229 | 날짜 또는 날짜별 집계 |
| [q4_matched_summary.csv](../data/processed/q4_matched_summary.csv) | 3 | 파일별 집계·비교 단위 |
| [q4_sensitivity.csv](../data/processed/q4_sensitivity.csv) | 39 | 파일별 집계·비교 단위 |
| [q4_summary.csv](../data/processed/q4_summary.csv) | 6 | 파일별 집계·비교 단위 |

## 열 이름

- `fq1_annual_finance.csv`: `code`, `name`, `period_end`, `frequency`, `is_estimate`, `revenue_100m_krw`, `operating_profit_100m_krw`, `operating_margin_pct`, `roe_pct`, `debt_ratio_pct`, `pbr_year_end_reported`, `source_url`, `retrieved_date`, `availability_date`, `quality_note`
- `fq1_company_results.csv`: `code`, `name`, `m23`, `m24`, `m25`, `delta`, `delta_prior`, `start_close`, `end_close`, `ret_pct`
- `fq1_enddate_sensitivity.csv`: `end_date`, `level_pearson`, `change_pearson`
- `fq1_leave_one_out.csv`: `excluded_code`, `excluded_name`, `metric`, `n`, `pearson`, `spearman`, `permutation_p`, `median_cut`, `high_n`, `low_n`, `high_mean`, `low_mean`, `spread`
- `fq1_margin_audit.csv`: `code`, `name`, `period_end`, `operating_margin_pct`, `calc_margin`, `gap_pp`
- `fq1_personal_prices.csv`: `code`, `name`, `date`, `close`
- `fq1_price_audit.csv`: `code`, `name`, `start_close_personal`, `end_close_personal`, `ret_pct_personal`, `start_close_public_raw`, `end_close_public_raw`, `ret_pct_public_raw`, `ret_pct_public_adjusted`
- `fq1_public_prices.csv`: `code`, `public_name`, `date`, `raw_close`
- `fq1_summary.csv`: `scenario`, `metric`, `n`, `pearson`, `spearman`, `permutation_p`, `median_cut`, `high_n`, `low_n`, `high_mean`, `low_mean`, `spread`
- `fq2_coverage.csv`: `id`, `event`, `full`, `reason`
- `fq2_event_paths.csv`: `id`, `code`, `name`, `quarter`, `event`, `date`, `tau`, `stock_return`, `market_return`, `ar`, `car`, `raw_cum`, `post_car`
- `fq2_event_results.csv`: `id`, `name`, `quarter`, `event`, `pre_car`, `ar0`, `car_0_5`, `car_0_end`, `car_full`, `post_1_end`, `raw_0_end`, `settle_day`, `direction`, `estimate_verified`, `surprise`
- `fq2_events_input.csv`: `code`, `quarter`, `announcement`, `timing`, `kind`, `actual`, `estimate`, `scope`, `source`, `estimate_source`, `estimate_note`, `name`, `id`, `event`, `estimate_verified`, `date_verification`
- `fq2_kospi_input.csv`: `date`, `close`, `kospi_return`
- `fq2_leave_one_firm_out.csv`: `excluded`, `n`, `mean_ar0`, `mean_car_0_10`
- `fq2_mean_path.csv`: `tau`, `n`, `mean_car`, `median_car`, `mean_ar`, `mean_post_car`, `mean_raw_cum`
- `fq2_prices_input.csv`: `code`, `public_name`, `date`, `raw_close`
- `fq2_sensitivity.csv`: `mode`, `h`, `tol`, `n`, `mean_ar0`, `mean_car_0_end`, `median_car_0_end`, `mean_raw_0_end`, `settled`, `continuation`, `reversal`, `small`
- `fq3_all_errors.csv`: `code`, `name`, `quarter`, `actual`, `announcement`, `actual_source`, `provider`, `estimate_date`, `estimate`, `estimate_source`, `reference`, `scope`, `status`, `note`, `verification_note`, `lead_days`, `error_pct`, `abs_error_pct`
- `fq3_forecasts_input.csv`: `code`, `name`, `quarter`, `actual`, `announcement`, `actual_source`, `provider`, `estimate_date`, `estimate`, `estimate_source`, `reference`, `scope`, `status`, `note`, `verification_note`
- `fq3_latest.csv`: `code`, `name`, `quarter`, `actual`, `announcement`, `actual_source`, `provider`, `estimate_date`, `estimate`, `estimate_source`, `reference`, `scope`, `status`, `note`, `verification_note`, `lead_days`, `error_pct`, `abs_error_pct`
- `fq3_revision_pairs.csv`: `code`, `name`, `quarter`, `provider`, `n`, `first_date`, `last_date`, `first_estimate`, `last_estimate`, `actual`, `first_error_pct`, `last_error_pct`, `first_abs_error_pct`, `last_abs_error_pct`, `abs_error_change_pp`, `estimate_change_pct`, `window_note`
- `fq3_sensitivity.csv`: `scenario`, `n`, `mean_error_pct`, `mape_pct`, `median_error_pct`, `positive_share_pct`
- `fq4_company_results.csv`: `code`, `name`, `debt_ratio_pct`, `sd_crash`, `sd_normal`, `sd_diff`, `sd_ratio`, `mean_crash`, `mean_normal`, `abs_crash`, `abs_normal`, `sd_all`, `group`
- `fq4_coverage.csv`: `code`, `calendar_days`, `valid_returns`, `excluded_returns`
- `fq4_daily_panel.csv`: `date`, `000040`, `000270`, `001390`, `003620`, `005380`, `381970`, `900140`, `market`, `signal`, `regime`
- `fq4_finance_input.csv`: `code`, `name`, `period_end`, `frequency`, `is_estimate`, `revenue_100m_krw`, `operating_profit_100m_krw`, `operating_margin_pct`, `roe_pct`, `debt_ratio_pct`, `pbr_year_end_reported`, `source_url`, `retrieved_date`, `availability_date`, `quality_note`
- `fq4_kospi_input.csv`: `date`, `close`, `kospi_return`
- `fq4_leave_one_out.csv`: `excluded_code`, `start`, `year`, `q`, `cut`, `normal`, `returns`, `excluded`, `regime`, `n`, `days`, `crash_days`, `normal_days`, `high_n`, `low_n`, `r_sd_crash`, `rho_sd_crash`, `high_sd_crash`, `low_sd_crash`, `r_sd_normal`, `rho_sd_normal`, `high_sd_normal`, `low_sd_normal`, `r_sd_diff`, `rho_sd_diff`, `high_sd_diff`, `low_sd_diff`, `r_sd_ratio`, `rho_sd_ratio`, `high_sd_ratio`, `low_sd_ratio`, `r_mean_crash`, `rho_mean_crash`, `high_mean_crash`, `low_mean_crash`, `r_abs_crash`, `rho_abs_crash`, `high_abs_crash`, `low_abs_crash`, `r_sd_all`, `rho_sd_all`, `high_sd_all`, `low_sd_all`
- `fq4_permutation.csv`: `metric`, `r`, `p`, `n_permutations`
- `fq4_prices_input.csv`: `code`, `name_ko`, `market`, `date`, `close_krw`, `volume`
- `fq4_sensitivity.csv`: `scenario`, `start`, `year`, `q`, `cut`, `normal`, `returns`, `excluded`, `regime`, `n`, `days`, `crash_days`, `normal_days`, `high_n`, `low_n`, `r_sd_crash`, `rho_sd_crash`, `high_sd_crash`, `low_sd_crash`, `r_sd_normal`, `rho_sd_normal`, `high_sd_normal`, `low_sd_normal`, `r_sd_diff`, `rho_sd_diff`, `high_sd_diff`, `low_sd_diff`, `r_sd_ratio`, `rho_sd_ratio`, `high_sd_ratio`, `low_sd_ratio`, `r_mean_crash`, `rho_mean_crash`, `high_mean_crash`, `low_mean_crash`, `r_abs_crash`, `rho_abs_crash`, `high_abs_crash`, `low_abs_crash`, `r_sd_all`, `rho_sd_all`, `high_sd_all`, `low_sd_all`
- `fq5_annual_input.csv`: `code`, `name`, `period_end`, `frequency`, `is_estimate`, `revenue_100m_krw`, `operating_profit_100m_krw`, `operating_margin_pct`, `roe_pct`, `debt_ratio_pct`, `pbr_year_end_reported`, `source_url`, `retrieved_date`, `availability_date`, `quality_note`
- `fq5_company_results.csv`: `code`, `pbr_2023`, `pbr_2024`, `pbr_2025`, `roe_2023`, `roe_2024`, `roe_2025`, `name`, `return_2026-09-02`, `return_2026-10-16`, `pbr_change_24_25`, `low_2024`, `resolved_2025`, `low_2025`
- `fq5_pbr_change_correlation.csv`: `n`, `pearson`, `spearman`, `permutation_p`, `permutations`
- `fq5_prices_input.csv`: `code`, `name`, `date`, `close`
- `fq5_recent_pbr_input.csv`: `date`, `code`, `name`, `pbr`
- `fq5_recent_summary.csv`: `scope`, `first`, `last`, `observations`, `n`, `threshold`, `start_low`, `end_low`, `resolved`, `ever_crossed`
- `fq5_return_correlations.csv`: `threshold`, `end`, `group`, `n`, `pearson`, `spearman`
- `fq5_return_groups.csv`: `threshold`, `end`, `group`, `n`, `mean_return`, `median_return`
- `fq5_roe_transition_groups.csv`: `start`, `end`, `threshold`, `roe_rule`, `roe_cut`, `group`, `n`, `resolved`, `resolution_pct`, `mean_pbr_change`
- `fq5_transitions.csv`: `start`, `end`, `threshold`, `n`, `start_low`, `end_low`, `persist`, `resolved`, `new_low`, `resolution_pct`
- `q1_audit_summary.csv`: `date`, `rows`, `old_valid`, `new_valid`, `changed`, `included`, `recovered`
- `q1_baseline.csv`: `sample`, `n_start`, `n_end`, `eligible_start_top`, `retained`, `expected_random`, `p_random_ge_observed`
- `q1_classification_sensitivity.csv`: `sector`, `cap_start_dynamic`, `rank_start_dynamic`, `cap_end_dynamic`, `rank_end_dynamic`, `change_dynamic`, `cap_start_fixed`, `rank_start_fixed`, `cap_end_fixed`, `rank_end_fixed`, `change_fixed`
- `q1_common_ranks.csv`: `code`, `name_start`, `sector_start`, `mktcap_new_100mn_start`, `rank_start`, `name_end`, `sector_end`, `mktcap_new_100mn_end`, `rank_end`, `_merge`, `top_start`, `top_end`, `top_status`, `common_rank_start`, `common_rank_end`, `signed_move`, `absolute_move`
- `q1_endpoint_mktcap_audit.csv`: `date`, `code`, `archive_code`, `name`, `sector`, `market`, `close`, `mktcap_old_100mn`, `mktcap_new_100mn`, `cap_error`
- `q1_sector_mobility.csv`: `sector_start`, `n`, `mean_abs_move`, `mean_signed_move`
- `q1_sector_sensitivity.csv`: `sector`, `cap_start_all`, `rank_start_all`, `cap_end_all`, `rank_end_all`, `change_all`, `cap_start_common`, `rank_start_common`, `cap_end_common`, `rank_end_common`, `change_common`
- `q1_stock_ranks.csv`: `code`, `name_start`, `sector_start`, `mktcap_new_100mn_start`, `rank_start`, `name_end`, `sector_end`, `mktcap_new_100mn_end`, `rank_end`, `_merge`, `top_start`, `top_end`, `top_status`
- `q1_top30.csv`: `code`, `name_start`, `sector_start`, `mktcap_new_100mn_start`, `rank_start`, `name_end`, `sector_end`, `mktcap_new_100mn_end`, `rank_end`, `_merge`, `top_start`, `top_end`, `top_status`
- `q2_contributions.csv`: `sector`, `days`, `avg_return`, `avg_contribution`, `baseline`, `median_n`, `rank`
- `q2_daily_contributions.csv`: `date`, `sector`, `n_stocks`, `r`, `k`, `center`, `sq`, `contrib`, `baseline`
- `q2_daily_dispersion.csv`: `date`, `k`, `variance`, `mean`, `sample_variance`, `ma20`
- `q2_kospi_input.csv`: `date`, `close`, `kospi_return`
- `q2_market_groups.csv`: `large_move`, `mean`, `median`, `size`
- `q2_market_matched.csv`: `date`, `k`, `variance`, `mean`, `sample_variance`, `ma20`, `kospi_return`, `large_move`
- `q2_market_regression.csv`: `sector`, `days`, `beta`, `corr`, `r2`, `sd`, `residual_sd`
- `q2_market_unmatched.csv`: `date`, `k`, `variance`, `mean`, `sample_variance`, `ma20`, `kospi_return`
- `q2_peak_drivers.csv`: `date`, `sector`, `n_stocks`, `r`, `k`, `center`, `sq`, `contrib`, `baseline`
- `q2_sector_input.csv.gz`: `date`, `sector`, `n_stocks`, `mean_return`, `median_return`, `mean_return_no_extreme`, `n_extreme`
- `q2_sector_summary.csv`: `sector`, `days`, `avg_return`, `avg_contribution`, `baseline`, `median_n`, `rank`, `cumulative_pct`
- `q2_sensitivity.csv`: `variant`, `rows`, `sectors`, `mean_variance`, `median_variance`, `max_variance`, `max_date`, `top_sector`
- `q2_sensitivity_sectors.csv`: `sector`, `days`, `avg_return`, `avg_contribution`, `baseline`, `median_n`, `rank`, `variant`
- `q2_yearly.csv`: `year`, `mean`, `median`, `size`
- `q3_coverage.csv`: `sector`, `valid_days`, `included`
- `q3_group_market_pairs.csv`: `group`, `sector`, `pearson_market`, `adjusted_market`
- `q3_group_pairs.csv`: `group`, `sector_a`, `sector_b`, `pearson`, `adjusted_proxy`
- `q3_groups.csv`: `quantile`, `threshold`, `group`, `n_days`, `market_variance`, `delta`, `mean_corr`, `adjusted_pair_mean`, `mean_market_corr`, `adjusted_market_mean`, `residual_mean`
- `q3_kospi_input.csv`: `date`, `close`, `kospi_return`
- `q3_pairs.csv`: `sector_a`, `sector_b`, `pearson`, `spearman`, `residual_corr`
- `q3_panel.csv`: `date`, `IT서비스`, `가구`, `가스유틸리티`, `가정용기기와용품`, `가정용품`, `건강관리장비와용품`, `건설`, `건축자재`, `건축제품`, `게임엔터테인먼트`, `광고`, `교육서비스`, `기계`, `다각화된통신서비스`, `담배`, `도로와철도운송`, `디스플레이장비및부품`, `디스플레이패널`, `레저용장비와제품`, `무선통신서비스`, `무역회사와판매업체`, `반도체와반도체장비`, `방송과엔터테인먼트`, `백화점과일반상점`, `복합기업`, `복합유틸리티`, `부동산`, `비철금속`, `사무용전자제품`, `상업서비스와공급품`, `생명보험`, `생물공학`, `석유와가스`, `섬유,의류,신발,호화품`, `소프트웨어`, `손해보험`, `식품`, `식품과기본식료품소매`, `양방향미디어와서비스`, `에너지장비및서비스`, `우주항공과국방`, `운송인프라`, `은행`, `음료`, `인터넷과카탈로그소매`, `자동차`, `자동차부품`, `전기유틸리티`, `전기장비`, `전기제품`, `전자장비와기기`, `전자제품`, `제약`, `조선`, `종이와목재`, `증권`, `창업투자`, `철강`, `출판`, `카드`, `컴퓨터와주변기기`, `통신장비`, `판매업체`, `포장재`, `항공사`, `항공화물운송과물류`, `해운사`, `핸드셋`, `호텔,레스토랑,레저`, `화장품`, `화학`, `kospi_return`
- `q3_peak_influence.csv`: `date`, `market_return`, `corr_without_day`
- `q3_rolling.csv`: `window`, `method`, `start`, `date`, `mean_corr`
- `q3_rolling_summary.csv`: `window`, `method`, `min`, `max`, `mean`
- `q3_sector_input.csv.gz`: `date`, `sector`, `n_stocks`, `mean_return`, `median_return`, `mean_return_no_extreme`, `n_extreme`
- `q3_sectors.csv`: `sector`, `mean_other_corr`, `kospi_corr`, `beta`
- `q3_sensitivity.csv`: `method`, `days`, `sectors`, `mean_corr`
- `q3_yearly.csv`: `year`, `days`, `mean_corr`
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
