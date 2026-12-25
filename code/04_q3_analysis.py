from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib import font_manager
ROOT=Path(__file__).resolve().parents[1]; D=ROOT/'data/processed'; F=ROOT/'figures'
F.mkdir(exist_ok=True)
for font in ['NanumGothic','Malgun Gothic','Noto Sans CJK KR','AppleGothic']:
    if font in {f.name for f in font_manager.fontManager.ttflist}:
        plt.rcParams['font.family']=font; break
else: print('Warning: Korean font not found')
plt.rcParams.update({'axes.unicode_minus':False,'font.size':12,'figure.facecolor':'white','savefig.facecolor':'white'})
def save(x,name): x.to_csv(D/f'q3_{name}.csv',index=False,encoding='utf-8-sig')
def pairs(c): return c.to_numpy()[np.triu_indices(len(c),1)]
def avg(c): return np.nanmean(pairs(c))
def adj(r,d): return r/np.sqrt(1+d*(1-r*r))
s=pd.read_csv(D/'q3_sector_input.csv.gz',parse_dates=['date']); k=pd.read_csv(D/'q3_kospi_input.csv',parse_dates=['date']).dropna(subset=['kospi_return']).set_index('date').kospi_return
assert not s.duplicated(['date','sector']).any() and k.index.is_unique
allx=s.pivot(index='date',columns='sector',values='mean_return_no_extreme').dropna(axis=1,how='all').sort_index()
a=allx.join(k,how='inner'); m=a.pop('kospi_return'); x=a.dropna(axis=1); n=len(x); K=x.shape[1]
save(pd.DataFrame({'sector':a.columns,'valid_days':a.notna().sum().values,'included':a.notna().all().values}),'coverage')
save(x.assign(kospi_return=m).reset_index(),'panel')
c=x.corr(); v=pairs(c); iu=np.triu_indices(K,1)
pt=pd.DataFrame({'sector_a':x.columns[iu[0]],'sector_b':x.columns[iu[1]],'pearson':v,'spearman':pairs(x.corr(method='spearman'))})
# external index regression, not the mean of these same sectors
z=np.column_stack([np.ones(n),m]); coef=np.linalg.lstsq(z,x.to_numpy(),rcond=None)[0]; e=pd.DataFrame(x.to_numpy()-z@coef,index=x.index,columns=x.columns)
pt['residual_corr']=pairs(e.corr()); save(pt.sort_values('pearson',ascending=False),'pairs')
sc=pd.DataFrame({'sector':x.columns,'mean_other_corr':(c.sum()-1).values/(K-1),'kospi_corr':x.corrwith(m).values,'beta':coef[1]});save(sc.sort_values('mean_other_corr',ascending=False),'sectors')
roll=[]
for w in [30,60,120]:
 for method in ['pearson','spearman']:
  for end in range(w,n+1):
   p=x.iloc[end-w:end]; roll.append((w,method,p.index[0],p.index[-1],avg(p.corr(method=method))))
r=pd.DataFrame(roll,columns=['window','method','start','date','mean_corr']);save(r,'rolling')
rs=r.groupby(['window','method']).mean_corr.agg(['min','max','mean']).reset_index();save(rs,'rolling_summary')
base=r[(r.window==60)&(r.method=='pearson')]; peak=base.loc[base.mean_corr.idxmax()]; trough=base.loc[base.mean_corr.idxmin()]; win=x.loc[peak.start:peak.date]; peak_day=m.loc[win.index].abs().idxmax(); drop=avg(win.drop(index=peak_day).corr()); inf=pd.DataFrame({'date':win.index,'market_return':m.loc[win.index].values,'corr_without_day':[avg(win.drop(index=i).corr()) for i in win.index]});save(inf,'peak_influence')
# matched days, fixed panel, quantile groups; common-market variance proxy for pairwise adjustment
rows=[]; pairgroups=[]; marketrows=[]
for q in [.80,.90,.95]:
 threshold=m.abs().quantile(q); high=m.abs()>=threshold; calm=~high
 delta=m[high].var()/m[calm].var()-1
 for label, mask in [('normal',calm),('extreme',high),('up',high&(m>0)),('down',high&(m<0))]:
  cc=x.loc[mask].corr(); vals=pairs(cc); mc=x.loc[mask].corrwith(m[mask]);
  corrected=adj(vals,delta) if label=='extreme' else np.full_like(vals,np.nan)
  mc_adj=adj(mc,delta) if label=='extreme' else pd.Series(np.nan,index=x.columns)
  rows.append(dict(quantile=q,threshold=threshold,group=label,n_days=int(mask.sum()),market_variance=m[mask].var(),delta=delta if label=='extreme' else np.nan,mean_corr=np.mean(vals),adjusted_pair_mean=np.mean(corrected),mean_market_corr=mc.mean(),adjusted_market_mean=mc_adj.mean(),residual_mean=avg(e.loc[mask].corr())))
  if q==.9:
   for i,j,p,ad in zip(x.columns[iu[0]],x.columns[iu[1]],vals,corrected): pairgroups.append((label,i,j,p,ad))
   for sec,p,ad in zip(x.columns,mc,mc_adj): marketrows.append((label,sec,p,ad))
g=pd.DataFrame(rows);save(g,'groups'); save(pd.DataFrame(pairgroups,columns=['group','sector_a','sector_b','pearson','adjusted_proxy']),'group_pairs');save(pd.DataFrame(marketrows,columns=['group','sector','pearson_market','adjusted_market']),'group_market_pairs')
sens=pd.DataFrame([('matched balanced Pearson',n,K,avg(c)),('matched balanced Spearman',n,K,avg(x.corr(method='spearman'))),('matched pairwise Pearson',n,a.shape[1],avg(a.corr())),('all archive pairwise Pearson',len(allx),allx.shape[1],avg(allx.corr())),('matched balanced min 5 median stocks',n,0,np.nan)],columns=['method','days','sectors','mean_corr'])
med=s[s.date.isin(x.index)].groupby('sector').n_stocks.median(); large=x.loc[:,[i for i in x if med[i]>=5]];sens.loc[4,['sectors','mean_corr']]=[large.shape[1],avg(large.corr())];save(sens,'sensitivity')
# year results
save(pd.DataFrame([{'year':yr,'days':len(p),'mean_corr':avg(p.corr())} for yr,p in x.groupby(x.index.year)]),'yearly')
fig,ax=plt.subplots(2,1,figsize=(8,6.5),sharex=True,gridspec_kw={'height_ratios':[2,1]});
for w in [30,60,120]:
 p=r[(r.window==w)&(r.method=='pearson')].set_index('date').mean_corr; p=p.reindex(p.index.union(pd.DatetimeIndex([b-pd.Timedelta(days=1) for a,b in zip(p.index[:-1],p.index[1:]) if (b-a).days>7]))).sort_index(); ax[0].plot(p.index,p,label=f'{w}일',lw=1.6 if w==60 else .95,alpha=1 if w==60 else .7)
ax[0].axhline(avg(c),ls='--',color='gray',label='전체 기간');ax[0].set_ylabel('평균 상관계수');ax[0].legend(ncol=2,fontsize=10);ax[0].set_title('이동 창 길이에 따라 동조화의 크기가 달라진다');ax[1].bar(m.index,m,width=1.6,color='#737373');ax[1].axhline(0,color='black',lw=.5);ax[1].set_ylabel('코스피 수익률(%)');ax[1].set_xlabel('날짜');ax[1].xaxis.set_major_locator(mdates.MonthLocator(interval=4));ax[1].xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m'));fig.text(.06,.01,f'출처: 수업 아카이브 업종 집계·코스피, 2024-03-27~2026-09-02, {n}일·{K}개 업종',fontsize=9);fig.tight_layout(rect=(0,.035,1,1));fig.savefig(F/'fig05_q3_rolling.png',dpi=200);plt.close(fig)
p=g[g['quantile']==.9].set_index('group'); normal=p.loc['normal','mean_corr']; labels=['보통일','급변일','급변일 보정*','급등일','급락일']; values=[normal,p.loc['extreme','mean_corr'],p.loc['extreme','adjusted_pair_mean'],p.loc['up','mean_corr'],p.loc['down','mean_corr']];fig,ax=plt.subplots(figsize=(8,5)); bars=ax.bar(labels,values,color=['#999999','#4278a5','#dfa35a','#4278a5','#4278a5']);ax.bar_label(bars,fmt='%.3f',padding=4);ax.axhline(normal,ls='--',color='gray');ax.set_ylim(min(0,min(values)-.1),max(values)+.15);ax.set_ylabel('업종 쌍 평균 상관계수');ax.set_title('급변일 상관과 시장 분산 보정 결과');fig.text(.05,.045,'* 시장 분산비를 업종 쌍에 공통 적용한 기술적 보정(엄밀한 전염 검정 아님).',fontsize=9);fig.text(.05,.015,f'출처: 수업 아카이브·코스피, 2024-03-27~2026-09-02, {n}일·{K}개 업종',fontsize=9);fig.tight_layout(rect=(0,.085,1,1));fig.savefig(F/'fig06_q3_regimes.png',dpi=200);plt.close(fig)
print('panel',n,K,'pairs',len(v),'mean',avg(c),'median',np.median(v),'pos',(v>0).mean(),'residual',avg(e.corr()));print('peak',peak.to_dict(),'trough',trough.to_dict(),'peak market day',peak_day,m[peak_day],'without',drop);print(g.to_string(index=False));print(rs.to_string(index=False));print(sens.to_string(index=False));print(sc[sc.sector.isin(['자동차','자동차부품'])]);print(pt.sort_values('pearson').head(3));print(pt.sort_values('pearson').tail(3));print('auto pair',c.loc['자동차','자동차부품']); print('peak influence',inf.sort_values('corr_without_day').head(3)); print('period',x.index.min(),x.index.max())
