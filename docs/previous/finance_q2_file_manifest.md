# CSV 파일 목록

| 파일 | 행 수 | 관측 단위 | 열 |
|---|---:|---|---|
| fq2_coverage.csv | 11 | 사건 후보 | id, event, full, reason |
| fq2_event_paths.csv | 210 | 사건×상대 거래일 | id, code, name, quarter, event, date, tau, stock_return, market_return, ar, car, raw_cum, post_car |
| fq2_event_results.csv | 10 | 사건 | id, name, quarter, event, pre_car, ar0, car_0_5, car_0_end, car_full, post_1_end, raw_0_end, settle_day, direction, estimate_verified, surprise |
| fq2_events_input.csv | 11 | 사건 후보 | code, quarter, announcement, timing, kind, actual, estimate, scope, source, estimate_source, estimate_note, name, id, event, estimate_verified, date_verification |
| fq2_kospi_input.csv | 105 | 일자 | date, close, kospi_return |
| fq2_leave_one_firm_out.csv | 7 | 제외 기업 | excluded, n, mean_ar0, mean_car_0_10 |
| fq2_mean_path.csv | 21 | 상대 거래일 | tau, n, mean_car, median_car, mean_ar, mean_post_car, mean_raw_cum |
| fq2_prices_input.csv | 735 | 종목×일자 | code, public_name, date, raw_close |
| fq2_sensitivity.csv | 6 | 분석 설정 | mode, h, tol, n, mean_ar0, mean_car_0_end, median_car_0_end, mean_raw_0_end, settled, continuation, reversal, small |
