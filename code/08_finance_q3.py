from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
ROOT=Path(__file__).resolve().parents[1]
D=ROOT/'data/processed'; F=ROOT/'figures'
F.mkdir(exist_ok=True)
plt.rcParams.update({'font.family':'NanumGothic' if any(f.name=='NanumGothic' for f in font_manager.fontManager.ttflist) else 'DejaVu Sans','axes.unicode_minus':False,'font.size':12,'figure.facecolor':'white','axes.facecolor':'white'})
f=pd.read_csv(D/'fq3_forecasts_input.csv',dtype={'code':str}); f['estimate_date']=pd.to_datetime(f.estimate_date,errors='coerce'); f['announcement']=pd.to_datetime(f.announcement)
f['lead_days']=(f.announcement-f.estimate_date).dt.days
f['error_pct']=100*(f.estimate-f.actual)/f.actual.abs().replace(0,np.nan)
f['abs_error_pct']=f.error_pct.abs()
p=f[(f.status=='pre')&f.lead_days.ge(0)&f.error_pct.notna()].sort_values('estimate_date').copy()
assert len(p)==13 and p[['code','quarter','provider','estimate_date']].duplicated().sum()==0
latest=p.groupby(['code','quarter']).tail(1).copy(); first=p.groupby(['code','quarter']).head(1).copy(); ref=p[p.reference.eq(1)].copy()
def summary(label,g):
 return dict(scenario=label,n=len(g),mean_error_pct=g.error_pct.mean(),mape_pct=g.abs_error_pct.mean(),median_error_pct=g.error_pct.median(),positive_share_pct=100*g.error_pct.gt(0).mean())
rows=[summary('latest_per_firm_quarter',latest),summary('earliest_per_firm_quarter',first),summary('q2_reference',ref),summary('all_pre_records_repeated',p),summary('latest_exclude_kia_2025Q3',latest[~((latest.code=='000270')&(latest.quarter=='2025Q3'))]),summary('latest_strictly_before_day',p[p.lead_days.gt(0)].groupby(['code','quarter']).tail(1)),summary('latest_with_unverified_post',pd.concat([latest,f[f.status=='post']]))]
rev=[]
for (code,q,provider),g in p.groupby(['code','quarter','provider']):
 if len(g)<2: continue
 a,b=g.iloc[0],g.iloc[-1];rev.append(dict(code=code,name=a['name'],quarter=q,provider=provider,n=len(g),first_date=a.estimate_date,last_date=b.estimate_date,first_estimate=a.estimate,last_estimate=b.estimate,actual=a.actual,first_error_pct=a.error_pct,last_error_pct=b.error_pct,first_abs_error_pct=a.abs_error_pct,last_abs_error_pct=b.abs_error_pct,abs_error_change_pp=b.abs_error_pct-a.abs_error_pct,estimate_change_pct=100*(b.estimate/a.estimate-1),window_note='집계 창 2개월→1개월' if provider=='연합인포맥스' else '동일 제공기관이나 구성 애널리스트 미확인'))
r=pd.DataFrame(rev)
for name,g in [('fq3_all_errors',f),('fq3_latest',latest),('fq3_revision_pairs',r),('fq3_sensitivity',pd.DataFrame(rows))]:g.to_csv(D/(name+'.csv'),index=False,encoding='utf-8-sig')
print(pd.DataFrame(rows).to_string(index=False));print(r.to_string(index=False));print('paired mean',r.first_abs_error_pct.mean(),r.last_abs_error_pct.mean())
# plot 13
l=latest.sort_values(['quarter','code']); labs=l['name']+' '+l.quarter
fig,ax=plt.subplots(figsize=(8,5),dpi=200); ax.barh(labs,l.error_pct,color=np.where(l.error_pct>0,'#326a95','#bd7951'));ax.axvline(0,color='black',lw=1);ax.invert_yaxis();ax.set_xlabel('추정 오차 (%)');ax.set_title('최근 공개 추정치의 오차는 기업·분기마다 다르다',fontsize=14);ax.set_xlim(-10,46);ax.grid(axis='x',alpha=.18)
for i,v in enumerate(l.error_pct):ax.text(v+(.5 if v>=0 else -.5),i,f'{v:+.2f}%',ha='left' if v>=0 else 'right',va='center',fontsize=11)
fig.text(.5,.015,'출처: 발표 전 기사 및 기업 실적 발표 | 2024 Q2–2026 Q2 중 6개 조합',ha='center',fontsize=10);fig.tight_layout(rect=(0,.055,1,1));fig.savefig(F/'fig13_fq3_errors.png');plt.close(fig)
# plot 14 panels, no invented intermediate values
fig,axs=plt.subplots(4,1,figsize=(8,11),dpi=200)
for ax,(_,row) in zip(axs,r.iterrows()):
 g=p[(p.code==row.code)&(p.quarter==row.quarter)&(p.provider==row.provider)].sort_values('lead_days',ascending=False);ax.plot(-g.lead_days,g.error_pct,'o--',color='#326a95',label='공개 추정 오차');ax.axhline(0,color='black',lw=1,label='실제와 일치');ax.set_title(f'{row["name"]} {row.quarter} · {row.provider}',fontsize=13);ax.set_ylabel('오차 (%)');ax.set_xlabel('발표일까지 상대 일수 (달력일)');ax.grid(alpha=.2);ax.set_xticks(sorted(set(-g.lead_days)));ax.legend(loc='best',fontsize=10)
fig.suptitle('동일 제공기관의 추정 오차 수정 경로 (관측점만 표시)',fontsize=15);fig.text(.5,.01,'점선은 관측점 연결이며 일별 추정치를 뜻하지 않음 | 연합인포맥스 집계 창 변경 주의',ha='center',fontsize=10);fig.tight_layout(rect=(0,.035,1,.96));fig.savefig(F/'fig14_fq3_revisions.png');plt.close(fig)
