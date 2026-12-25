from pathlib import Path
import numpy as np
import pandas as pd
from scipy.stats import pearsonr,spearmanr
from itertools import permutations
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
ROOT=Path(__file__).resolve().parents[1]; D=ROOT/'data/processed'; F=ROOT/'figures'
f=pd.read_csv(D/'fq4_finance_input.csv',dtype={'code':str});p=pd.read_csv(D/'fq4_prices_input.csv',dtype={'code':str});k=pd.read_csv(D/'fq4_kospi_input.csv').sort_values('date')
assert not p.duplicated(['code','date']).any() and not k.date.duplicated().any() and not f.duplicated(['code','period_end']).any()
# Align to KOSPI calendar, no forward filling and no cross-gap returns.
w=p.pivot(index='date',columns='code',values='close_krw').reindex(k.date); v=p.pivot(index='date',columns='code',values='volume').reindex(k.date)
raw=w.pct_change(fill_method=None)*100
w.loc[w.index<'2026-07-28','000040']*=5 # corporate action, first changed quote after suspension
r=w.pct_change(fill_method=None)*100
tradable=(v>0)&(v.shift()>0); clean=r.where(tradable)
market=k.set_index('date').close.pct_change(fill_method=None)*100
assert np.allclose(market.iloc[1:],k.set_index('date').kospi_return.iloc[1:],atol=1e-7)
# complete-case days ensure each comparison uses identical dates for all firms
# baseline 2025 year end debt, prices April onward (annual filing date not verified)
def analyze(start='2026-04-01',year='2025',q=.10,threshold=None,normal='other',returns='clean',excluded=(),regime='daily',fixed_days=None):
    ff=f[f.period_end.eq(year+'-12-31')].set_index('code').drop(list(excluded),errors='ignore'); cols=ff.index.tolist()
    rr={'clean':clean,'adjusted':r,'raw':raw}[returns][cols].loc[start:]; z=rr.join(market.rename('market')).dropna(); m=z.market
    if fixed_days is not None: z=z.loc[fixed_days]; m=z.market
    signal=m if regime=='daily' else (1+market/100).rolling(5).apply(np.prod,raw=True).sub(1).mul(100).reindex(z.index)
    cut=signal.quantile(q) if threshold is None else threshold
    crash=signal.le(cut); ordinary=~crash if normal=='other' else (signal.gt(cut)&signal.lt(signal.quantile(1-q)))
    assert crash.sum()>=2 and ordinary.sum()>=2
    a=z.loc[crash,cols]; b=z.loc[ordinary,cols]
    out=ff[['name','debt_ratio_pct']].copy();out['sd_crash']=a.std(ddof=1);out['sd_normal']=b.std(ddof=1);out['sd_diff']=out.sd_crash-out.sd_normal;out['sd_ratio']=out.sd_crash/out.sd_normal;out['mean_crash']=a.mean();out['mean_normal']=b.mean();out['abs_crash']=a.abs().mean();out['abs_normal']=b.abs().mean();out['sd_all']=z[cols].std(ddof=1)
    out['group']=np.where(out.debt_ratio_pct>=out.debt_ratio_pct.median(),'고부채','저부채');out=out.reset_index();
    summary=dict(start=start,year=year,q=q,cut=cut,normal=normal,returns=returns,excluded=';'.join(excluded),regime=regime,n=len(out),days=len(z),crash_days=int(crash.sum()),normal_days=int(ordinary.sum()),high_n=int(out.group.eq('고부채').sum()),low_n=int(out.group.eq('저부채').sum()))
    for metric in ['sd_crash','sd_normal','sd_diff','sd_ratio','mean_crash','abs_crash','sd_all']:
        x=out.debt_ratio_pct; y=out[metric]; summary['r_'+metric]=pearsonr(x,y).statistic; summary['rho_'+metric]=spearmanr(x,y).statistic;summary['high_'+metric]=out.loc[out.group.eq('고부채'),metric].mean();summary['low_'+metric]=out.loc[out.group.eq('저부채'),metric].mean()
    daily=z.copy();daily['signal']=signal;daily['regime']=np.where(crash,'crash',np.where(ordinary,'normal','excluded'));return out,summary,daily.reset_index()
def save(df,n):df.to_csv(D/f'fq4_{n}.csv',index=False,encoding='utf-8-sig')
base,s,daily=analyze();save(base,'company_results');save(daily,'daily_panel');
# Exact two-sided permutation reference for Pearson; requires exchangeable firm outcomes; descriptive only.
x=base.debt_ratio_pct.to_numpy(); tests=[]
for metric in ['sd_crash','sd_normal','sd_diff','sd_ratio']:
    y=base[metric].to_numpy(); xx=x-x.mean();yy=y-y.mean();den=np.linalg.norm(xx)*np.linalg.norm(yy);obs=xx@yy/den; vals=np.array([xx@np.array(t)/den for t in permutations(yy)]);tests.append(dict(metric=metric,r=obs,p=(np.abs(vals)>=abs(obs)-1e-12).mean(),n_permutations=len(vals)))
save(pd.DataFrame(tests),'permutation')
scenarios=[('기본',{}),('하위 5%',{'q':.05}),('하위 20%',{'q':.20}),('시장 -3% 이하',{'threshold':-3}),('보통일 중간 80%',{'normal':'middle'}),('5일 누적수익률 하위 10%',{'regime':'5day'}),('거래량 0 포함·병합 보정',{'returns':'adjusted'}),('거래량 0 포함·미보정 오류',{'returns':'raw'}),('2024년 부채·장기 기간',{'start':'2025-05-29','year':'2024'}),('자동차 제조 3사·동일 날짜',{'excluded':('000040','001390','381970','900140'),'fixed_days':daily.date.tolist()})]
sens=[]
for label,kw in scenarios:
    _,a,_=analyze(**kw);sens.append({'scenario':label,**a})
save(pd.DataFrame(sens),'sensitivity'); loo=[]
for code in base.code:
    _,a,_=analyze(excluded=(code,),fixed_days=daily.date.tolist());loo.append({'excluded_code':code,**a})
save(pd.DataFrame(loo),'leave_one_out');
# coverage for baseline: sequential return validity per company and intersected calendar
sel=clean.loc['2026-04-01':]; cov=pd.DataFrame({'code':sel.columns,'calendar_days':len(sel),'valid_returns':sel.notna().sum().values,'excluded_returns':sel.isna().sum().values});save(cov,'coverage')
print('BASE\n',base.to_string(index=False));print('SUMMARY\n',pd.Series(s).to_string());print('SENS\n',pd.DataFrame(sens)[['scenario','n','days','crash_days','normal_days','cut','r_sd_crash','r_sd_diff','r_sd_ratio','high_sd_crash','low_sd_crash','high_sd_normal','low_sd_normal']].to_string(index=False));print('LOO\n',pd.DataFrame(loo)[['excluded_code','r_sd_crash','r_sd_diff','r_sd_ratio']].to_string(index=False));print(pd.DataFrame(tests));print(cov);print('CRASH DATES',daily[daily.regime=='crash'][['date','market']].to_string(index=False))
font='NanumGothic' if 'NanumGothic' in {a.name for a in font_manager.fontManager.ttflist} else 'DejaVu Sans';plt.rcParams.update({'font.family':font,'axes.unicode_minus':False,'font.size':12,'figure.facecolor':'white'})
b=base.sort_values('debt_ratio_pct'); pos=np.arange(len(b));fig,ax=plt.subplots(figsize=(8,5.6),dpi=200);ax.barh(pos-.18,b.sd_normal,.34,label='보통일',color='#9ca9b5');ax.barh(pos+.18,b.sd_crash,.34,label='급락일',color='#236792');ax.set_yticks(pos,[f'{n} ({d:.1f}%)' for n,d in zip(b.name,b.debt_ratio_pct)]);ax.set(xlabel='일별 수익률 표준편차 (%p)',title='부채비율과 시장 급락일·보통일 변동성');ax.legend();ax.grid(axis='x',alpha=.2);fig.tight_layout();fig.savefig(F/'fig15_fq4_volatility.png',facecolor='white');plt.close(fig)
fig,axs=plt.subplots(2,1,figsize=(8,8),dpi=200);short={'381970':'381970','900140':'LVMC'}
for ax,metric,title in zip(axs,['sd_crash','sd_diff'],['급락일 변동성','급락일 - 보통일 변동성 차이']):
    ax.scatter(b.debt_ratio_pct,b[metric],color='#236792',s=38);xx=np.array([b.debt_ratio_pct.min(),b.debt_ratio_pct.max()]);coef=np.polyfit(b.debt_ratio_pct,b[metric],1);ax.plot(xx,np.polyval(coef,xx),ls='--',color='#777');
    for _,row in b.iterrows():ax.annotate(short.get(row.code,row['name']),(row.debt_ratio_pct,row[metric]),xytext=(4,5),textcoords='offset points',fontsize=10)
    ax.set(xlabel='2025년 말 부채비율 (%)',ylabel='표준편차 또는 차이 (%p)',title=f'{title} (Pearson r={s["r_"+metric]:.3f})');ax.grid(alpha=.16);ax.margins(.14)
fig.tight_layout();fig.savefig(F/'fig16_fq4_leverage_scatter.png',facecolor='white');plt.close(fig)
