# 금융통계 기말 프로젝트 — 통합 검토용 저장소

**[최종 통합 보고서 읽기](report/report.md)** · [제출 전 점검표](docs/submission_checklist.md)

아래는 로컬 재현용 묶음이다. 공개 제출 전 입력 파일의 재배포 허용 여부를 확인해야 하며 원자료, 개인 경로, 토큰 등은 올리지 않는다. 학교 아카이브 전체 재현 및 대체 자료 허용 여부는 미확인이다. `final` 태그는 아직 만들지 않았다.

## 아홉 질문의 결론

| 질문 | 결론 |
|---|---|
| 공통 Q1 | 상위 30종목 중 20개(66.7%)가 유지되어 무작위 기대 0.34개를 웃돌았고, 공통 표본 5종목 이상 업종 중 전기장비의 평균 절대 순위 이동은 125.62등으로 가장 컸다. |
| 공통 Q2 | 업종 간 평균 분산은 2025년 1.46에서 2026년 2.99%p²로 증가했고 복합유틸리티 기여율은 5.44%로 가장 높았으나 최소 종목 수 5개 기준에서는 전기장비가 1위였다. |
| 공통 Q3 | 71개 업종의 평균 상관은 0.548이며 급변일 0.770은 보통일 0.420보다 높았지만 시장 분산비 보정 후 0.269로 낮아졌다. |
| 공통 Q4 | 대체 공개 자료에서 거래량 급증군의 20일 평균 수익률은 1.94%, 일반군은 0.68%였지만 중앙값(-2.10%, -1.64%)과 시장 대비 성과는 반대였고 평균 절대수익률은 16.16%, 13.35%로 급증군이 높았다. |
| 재무 Q1 | 7개 기업에서 2025년 영업이익률 수준과 이후 주가수익률 상관은 0.309, 개선폭과의 상관은 -0.341로 수준과 개선의 관계가 달랐다. |
| 재무 Q2 | 실적 발표 10건의 발표 당일 평균 AR은 -2.70%p, D0~D+10 평균 CAR은 -7.34%p였으며 안정화 기준 충족은 1건이었다. |
| 재무 Q3 | 현대차·기아 6개 기업·분기 조합의 최근 추정치 평균 절대오차는 10.05%, 낙관적 추정 비율은 50%였고 반복 관측 4건 중 3건에서 절대오차가 줄었다. |
| 재무 Q4 | 고부채군 급락일 평균 변동성은 3.53%p, 저부채군은 2.33%p였지만 부채비율과 변동성 증가폭 상관은 0.109로 낮고 기준에 민감했다. |
| 재무 Q5 | 2024년 저PBR 6개 기업은 2025년에도 모두 1배 미만(해소율 0%)이었으며 고·저ROE 집단 모두 해소 사례가 없었다. |

## 실행 방법

통합 복사본에서 Python 02~04, 06~10의 실행이 정상 종료되었다. Q4 통합 재실행은 시간 제한으로 완료되지 않았으며 이전 산출물을 보존하였다. 자세한 사항은 [통합 검증 기록](docs/integration_check.md)을 참조한다.

Python 3 환경(기존 실행 시 3.13)을 준비하고 한글 글꼴(예: 나눔고딕)을 설치한다. 저장소 루트에서 다음 순서대로 실행한다. Q4의 외부 입력은 사용자가 보관한 `daily_prices.zip` 또는 동일 CSV를 저장소 밖에 보관하고 경로를 지정한다. 해당 원본 파일은 포함하지 않는다.

```bash
python -m pip install -r requirements.txt
python code/02_q1.py
python code/03_q2_analysis.py
python code/04_q3_analysis.py
python code/05_q4_analysis.py --input "C:/path/to/daily_prices.zip"
python code/06_finance_q1.py
python code/07_finance_q2.py
python code/08_finance_q3.py
python code/09_finance_q4.py
python code/10_finance_q5.py
```

Q4 입력 출처: https://huggingface.co/datasets/aikstockdata/korea-equity-daily ; 기존 CSV SHA-256 `5d52f9d94d4c00d04799438e57b702fde10faa8b32bb10ff0ed6f91908a6c7e4`. 원본 재배포 조건 https://aikstockdata.com/licenses/aiksd-public-1.1.txt 확인 필요. 공개 데이터와 사용자 파일의 바이트 동일성은 미확인이다.

Q1 시총 원자료 재추출은 학교 서버에서 R의 `xml2`, `arrow`를 설치하고 `STOCK_HTML_ROOT`, `STOCK_CACHE_DIR`, `STOCK_OUTPUT_DIR` 환경변수로 경로를 지정한 뒤 `code/01_q1_mktcap_repair.R`을 실행한다. 산출 audit에서 `mktcap_raw`, `mktcap_context`를 제외하여 `data/processed/q1_endpoint_mktcap_audit.csv`로 보관한다. 이 단계는 포함된 가공 자료로 실행할 경우 생략한다. Q2~Q3 원본 HTML에서 집계 생성, Q4 공개 원자료 취득 및 재무 입력 복구 전체는 완전 자동 재현되지 않는다. 재무 Q1 입력 복구는 기존 HTML, 재무 CSV, 공개 가격 파일을 각각 `--html`, `--finance`, `--public`로 제공할 수 있다.

## 그림·코드·CSV 대응표

CSV 경로는 모두 `data/processed/`, 코드 경로는 `code/`이다.

| 그림 | 코드 | 입력 | 결과 |
|---|---|---|---|
| [1](figures/fig01_q1_top30.png) | [02_q1.py](code/02_q1.py) | q1_endpoint_mktcap_audit.csv | q1_baseline.csv |
| [2](figures/fig02_q1_mobility.png) | [02_q1.py](code/02_q1.py) | q1_endpoint_mktcap_audit.csv | q1_sector_mobility.csv |
| [3](figures/fig03_q2_dispersion.png) | [03_q2_analysis.py](code/03_q2_analysis.py) | q2_sector_input.csv.gz | q2_daily_dispersion.csv |
| [4](figures/fig04_q2_contributions.png) | [03_q2_analysis.py](code/03_q2_analysis.py) | q2_sector_input.csv.gz | q2_contributions.csv |
| [5](figures/fig05_q3_rolling.png) | [04_q3_analysis.py](code/04_q3_analysis.py) | q3_sector_input.csv.gz, q3_kospi_input.csv | q3_rolling.csv, q3_panel.csv |
| [6](figures/fig06_q3_regimes.png) | [04_q3_analysis.py](code/04_q3_analysis.py) | q3_sector_input.csv.gz, q3_kospi_input.csv | q3_groups.csv |
| [7](figures/fig07_q4_returns.png) | [05_q4_analysis.py](code/05_q4_analysis.py) | 외부 daily_prices.csv/zip, q4_kospi_input.csv | q4_summary.csv |
| [8](figures/fig08_q4_sensitivity.png) | [05_q4_analysis.py](code/05_q4_analysis.py) | 외부 daily_prices.csv/zip, q4_kospi_input.csv | q4_sensitivity.csv |
| [9](figures/fig09_fq1_profitability.png) | [06_finance_q1.py](code/06_finance_q1.py) | fq1_annual_finance.csv, fq1_personal_prices.csv, fq1_public_prices.csv | fq1_company_results.csv, fq1_summary.csv |
| [10](figures/fig10_fq1_leave_one_out.png) | [06_finance_q1.py](code/06_finance_q1.py) | fq1_annual_finance.csv, fq1_personal_prices.csv, fq1_public_prices.csv | fq1_leave_one_out.csv |
| [11](figures/fig11_fq2_event_path.png) | [07_finance_q2.py](code/07_finance_q2.py) | fq2_events_input.csv, fq2_prices_input.csv, fq2_kospi_input.csv | fq2_event_paths.csv, fq2_mean_path.csv |
| [12](figures/fig12_fq2_event_compare.png) | [07_finance_q2.py](code/07_finance_q2.py) | fq2_events_input.csv, fq2_prices_input.csv, fq2_kospi_input.csv | fq2_event_results.csv |
| [13](figures/fig13_fq3_errors.png) | [08_finance_q3.py](code/08_finance_q3.py) | fq3_forecasts_input.csv | fq3_latest.csv |
| [14](figures/fig14_fq3_revisions.png) | [08_finance_q3.py](code/08_finance_q3.py) | fq3_forecasts_input.csv | fq3_all_errors.csv, fq3_revision_pairs.csv |
| [15](figures/fig15_fq4_volatility.png) | [09_finance_q4.py](code/09_finance_q4.py) | fq4_finance_input.csv, fq4_prices_input.csv, fq4_kospi_input.csv | fq4_company_results.csv |
| [16](figures/fig16_fq4_leverage_scatter.png) | [09_finance_q4.py](code/09_finance_q4.py) | fq4_finance_input.csv, fq4_prices_input.csv, fq4_kospi_input.csv | fq4_company_results.csv |
| [17](figures/fig17_fq5_pbr_transition.png) | [10_finance_q5.py](code/10_finance_q5.py) | fq5_annual_input.csv, fq5_prices_input.csv, fq5_recent_pbr_input.csv | fq5_company_results.csv, fq5_transitions.csv |
| [18](figures/fig18_fq5_roe_return.png) | [10_finance_q5.py](code/10_finance_q5.py) | fq5_annual_input.csv, fq5_prices_input.csv, fq5_recent_pbr_input.csv | fq5_company_results.csv, fq5_return_groups.csv |

[전체 파일 명세](docs/file_manifest.md) · [AI 사용 기록](docs/ai_log.md) · [통합 검증 기록](docs/integration_check.md)
