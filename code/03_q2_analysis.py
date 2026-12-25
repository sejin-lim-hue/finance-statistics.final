from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm

ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/'data/processed'
FIG=ROOT/'figures'
FIG.mkdir(exist_ok=True)
d=pd.read_csv(DATA/'q2_sector_input.csv.gz',parse_dates=['date'])
k=pd.read_csv(DATA/'q2_kospi_input.csv',parse_dates=['date'])
assert not d.duplicated(['date','sector']).any()

def calc(d,col,min_n=1,fixed=False):
    x=d.loc[(d.n_stocks>=min_n)&d[col].notna(),['date','sector','n_stocks',col]].rename(columns={col:'r'}).copy()
    if fixed:
        good=x.groupby('sector').date.nunique()
        x=x[x.sector.isin(good[good==d.date.nunique()].index)].copy()
    g=x.groupby('date').r
    x['k']=g.transform('size')
    x['center']=g.transform('mean')
    x['sq']=(x.r-x.center)**2
    x['contrib']=100*x.sq/x.groupby('date').sq.transform('sum').replace(0,np.nan)
    x['baseline']=100/x.k
    day=x.groupby('date').agg(k=('k','first'),variance=('sq','mean'),mean=('center','first'))
    day['sample_variance']=day.variance*day.k/(day.k-1)
    s=x.groupby('sector').agg(days=('r','size'),avg_return=('r','mean'),avg_contribution=('contrib','mean'),baseline=('baseline','mean'),median_n=('n_stocks','median')).sort_values('avg_contribution',ascending=False)
    s['rank']=s.avg_contribution.rank(method='min',ascending=False).astype(int)
    return x,day,s

variants={'clean_mean':('mean_return_no_extreme',1,False),'raw_mean':('mean_return',1,False),'raw_median':('median_return',1,False),'min5':('mean_return_no_extreme',5,False),'balanced':('mean_return_no_extreme',1,True)}
res={n:calc(d,*v) for n,v in variants.items()}
x,day,s=res['clean_mean']
def save(df,name,index=False):
    df.to_csv(DATA/(name+'.csv'),index=index,encoding='utf-8-sig')
day['ma20']=day.variance.rolling(20,min_periods=20).mean()
save(day,'q2_daily_dispersion',True)
save(s,'q2_contributions',True)
save(x,'q2_daily_contributions')
save(pd.concat([v[2].assign(variant=n) for n,v in res.items()]),'q2_sensitivity_sectors',True)
save(pd.DataFrame([dict(variant=n,rows=len(a),sectors=len(c),mean_variance=b.variance.mean(),median_variance=b.variance.median(),max_variance=b.variance.max(),max_date=b.variance.idxmax(),top_sector=c.index[0]) for n,(a,b,c) in res.items()]),'q2_sensitivity')
year=day.groupby(day.index.year).variance.agg(['mean','median','size'])
year.index.name='year'
save(year,'q2_yearly',True)
mk=day.join(k.set_index('date')[['kospi_return']])
matched=mk.dropna(subset=['kospi_return']).copy()
q=matched.kospi_return.abs().quantile(.9)
matched['large_move']=matched.kospi_return.abs()>=q
save(matched,'q2_market_matched',True)
save(matched.groupby('large_move').variance.agg(['mean','median','size']),'q2_market_groups',True)
save(mk[mk.kospi_return.isna()],'q2_market_unmatched',True)
save(x[x.date.isin(day.variance.nlargest(5).index)].sort_values(['date','contrib'],ascending=[True,False]),'q2_peak_drivers')
# Cumulative observed returns (not necessarily common date coverage across sectors)
cum=x.sort_values('date').groupby('sector').r.apply(lambda v: ((1+v/100).prod()-1)*100).rename('cumulative_pct')
save(s.join(cum),'q2_sector_summary',True)
# Plot with Korean font installed; do not redistribute font.
names={f.name for f in fm.fontManager.ttflist}
font=next((n for n in ['NanumGothic','Noto Sans CJK KR','Malgun Gothic','AppleGothic'] if n in names),None)
if font is None: raise RuntimeError('Install a Korean font such as NanumGothic before drawing.')
plt.rcParams.update({'font.family':font,'axes.unicode_minus':False,'font.size':12,'figure.facecolor':'white','axes.facecolor':'white'})
fig,ax=plt.subplots(figsize=(8,5),dpi=200)
ax.plot(day.index,day.variance,color='#A3A9B3',lw=.75,label='일별 분산')
ax.plot(day.index,day.ma20,color='#176B91',lw=1.8,label='20일 이동평균')
ax.axhline(day.variance.median(),ls='--',color='#A85935',label='전체 기간 중앙값')
ax.set(title='2026년 업종 간 수익률 격차가 확대되었다',ylabel='분산 (%p²)',xlabel='아카이브 날짜')
ax.legend(loc='upper left',fontsize=12);ax.grid(axis='y',alpha=.2)
fig.autofmt_xdate();fig.text(.02,.015,'수업 아카이브 가공자료 | 2024-03-27~2026-09-02 | 591일, 78업종(유효)',fontsize=10)
fig.tight_layout(rect=[0,.055,1,1]);fig.savefig(FIG/'fig03_q2_dispersion.png',facecolor='white');plt.close(fig)
sel=s.head(8).copy()
sel=pd.concat([sel,s.loc[['자동차','자동차부품']]]).sort_values('avg_contribution')
fig,ax=plt.subplots(figsize=(8,5.6),dpi=200)
bars=ax.barh(sel.index,sel.avg_contribution,color=['#A85935' if v in ['자동차','자동차부품'] else '#176B91' for v in sel.index])
ax.axvline(s.baseline.mean(),color='#555555',ls='--',label='균등 기여 기준(약 1.28%)')
ax.bar_label(bars,fmt='%.2f',padding=3,fontsize=12)
ax.set(xlabel='일별 분산 기여율의 기간 평균 (%)',title='복합유틸리티의 평균 기여율이 가장 높았다',xlim=(0,6.3))
ax.legend(loc='lower right',fontsize=11);ax.grid(axis='x',alpha=.15)
fig.text(.02,.015,'수업 아카이브 가공자료 | 2024-03-27~2026-09-02 | 591일, 78업종(유효)',fontsize=10)
fig.tight_layout(rect=[0,.05,1,1]);fig.savefig(FIG/'fig04_q2_contributions.png',facecolor='white');plt.close(fig)
print(year)
print(s.head())
print('Matched dates:',len(matched),'Threshold:',q)

reg=[]
for sector in ['복합유틸리티','전기장비','자동차','자동차부품']:
    a=x[x.sector==sector].merge(k[['date','kospi_return']],on='date').dropna()
    rr=a.r.to_numpy(); mm=a.kospi_return.to_numpy()
    beta=np.cov(rr,mm,ddof=1)[0,1]/np.var(mm,ddof=1)
    corr=np.corrcoef(rr,mm)[0,1]
    reg.append(dict(sector=sector,days=len(a),beta=beta,corr=corr,r2=corr**2,sd=np.std(rr,ddof=1),residual_sd=np.std(rr-beta*mm,ddof=1)))
save(pd.DataFrame(reg),'q2_market_regression')
