from pathlib import Path
import itertools
import numpy as np
import pandas as pd
from scipy.stats import pearsonr, spearmanr
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
ROOT=Path(__file__).resolve().parents[1]; D=ROOT/'data/processed'; F=ROOT/'figures'
def load(n): return pd.read_csv(D/(n+'.csv'),dtype={'code':str})
def save(x,n): x.to_csv(D/(n+'.csv'),index=False,encoding='utf-8-sig')
a=load('fq5_annual_input'); p=load('fq5_prices_input'); recent=load('fq5_recent_pbr_input'); a['year']=a.period_end.str[:4].astype(int)
assert not a.duplicated(['code','year']).any() and not p.duplicated(['code','date']).any() and not recent.duplicated(['code','date']).any()
assert a.pbr_year_end_reported.gt(0).all() and a.roe_pct.notna().all() and p.close.gt(0).all()
assert a.groupby('code').year.nunique().eq(3).all()
wide=a.pivot(index='code',columns='year',values='pbr_year_end_reported').add_prefix('pbr_').join(a.pivot(index='code',columns='year',values='roe_pct').add_prefix('roe_')).join(a.drop_duplicates('code').set_index('code').name).reset_index()
for end in ['2026-09-02','2026-10-16']:
    q=p[p.date.isin(['2026-04-29',end])].pivot(index='code',columns='date',values='close'); wide=wide.merge((100*(q[end]/q['2026-04-29']-1)).rename('return_'+end),on='code',validate='one_to_one')
wide['pbr_change_24_25']=wide.pbr_2025-wide.pbr_2024
wide['low_2024']=wide.pbr_2024.lt(1); wide['resolved_2025']=wide.low_2024 & wide.pbr_2025.ge(1)
wide['low_2025']=wide.pbr_2025.lt(1)
save(wide,'fq5_company_results')
trans=[]; groups=[]
for start,end in [(2023,2024),(2023,2025),(2024,2025)]:
 for t in [.6,.8,1.0]:
    x,y=f'pbr_{start}',f'pbr_{end}'; roe=f'roe_{start}'; low=wide[wide[x]<t].copy(); other=wide[wide[x]>=t]; lo=low[y]<t; hi=other[y]>=t
    trans.append(dict(start=start,end=end,threshold=t,n=len(wide),start_low=len(low),end_low=int((wide[y]<t).sum()),persist=int(lo.sum()),resolved=int((~lo).sum()),new_low=int((~hi).sum()),resolution_pct=100*(~lo).mean() if len(low) else np.nan))
    if len(low):
     low['group']=np.where(low[roe]>=low[roe].median(),'high','low')
     for g,v in low.groupby('group'):
        groups.append(dict(start=start,end=end,threshold=t,roe_rule='start_low_median_ge',roe_cut=low[roe].median(),group=g,n=len(v),resolved=int(v[y].ge(t).sum()),resolution_pct=100*v[y].ge(t).mean(),mean_pbr_change=(v[y]-v[x]).mean()))
save(pd.DataFrame(trans),'fq5_transitions');save(pd.DataFrame(groups),'fq5_roe_transition_groups')
# Subsequent returns: 2025 year-end state, later observed price interval. No claim of point-in-time availability.
ret=[]; cor=[]
for t in [.6,.8,1.0]:
 for end in ['2026-09-02','2026-10-16']:
    col='return_'+end; low=wide[wide.pbr_2025<t]; other=wide[wide.pbr_2025>=t]
    for rule,sub in [('low_pbr',low),('not_low_pbr',other),('low_roe_positive',low[low.roe_2025>0]),('low_roe_negative',low[low.roe_2025<0]),('low_roe_zero',low[low.roe_2025==0]),('low_roe_high_median',low[low.roe_2025>=low.roe_2025.median()]),('low_roe_low_median',low[low.roe_2025<low.roe_2025.median()])]:
      ret.append(dict(threshold=t,end=end,group=rule,n=len(sub),mean_return=sub[col].mean(),median_return=sub[col].median()))
    for rule,sub in [('all',wide),('low_pbr',low),('low_ex_KR',low[low.code!='000040'])]:
      if len(sub)>=3 and sub.roe_2025.nunique()>1:
        r=pearsonr(sub.roe_2025,sub[col]).statistic; sp=spearmanr(sub.roe_2025,sub[col]).statistic
        cor.append(dict(threshold=t,end=end,group=rule,n=len(sub),pearson=r,spearman=sp))
save(pd.DataFrame(ret),'fq5_return_groups'); save(pd.DataFrame(cor),'fq5_return_correlations')
low=wide[wide.low_2024]; x=low.roe_2024; y=low.pbr_change_24_25
r=pearsonr(x,y).statistic; sp=spearmanr(x,y).statistic
# Exact permutation reference under exchangeability (descriptive, not causal).
z=np.asarray(x); z=(z-z.mean())/np.linalg.norm(z-z.mean()); w=np.asarray(y); w=(w-w.mean())/np.linalg.norm(w-w.mean()); null=np.array([np.dot(z,v) for v in itertools.permutations(w)]); perm=(np.abs(null)>=abs(r)-1e-12).mean()
save(pd.DataFrame([dict(n=len(low),pearson=r,spearman=sp,permutation_p=perm,permutations=len(null))]),'fq5_pbr_change_correlation')
# Supplement only: outside assigned period. Separate snapshot PBR source, no linking to year-end series.
rr=[]
for scope in ['7','10']:
 q=recent[recent.code.isin(wide.code)] if scope=='7' else recent
 w=q.pivot(index='code',columns='date',values='pbr'); first,last=w.columns.min(),w.columns.max()
 for t in [.6,.8,1.0]:
    valid=w[[first,last]].dropna(); low=valid[first]<t
    rr.append(dict(scope=scope,first=first,last=last,observations=len(q),n=len(valid),threshold=t,start_low=int(low.sum()),end_low=int((valid[last]<t).sum()),resolved=int((low & (valid[last]>=t)).sum()),ever_crossed=int((low & (w.loc[valid.index].max(axis=1)>=t)).sum())))
save(pd.DataFrame(rr),'fq5_recent_summary')
# Figures: Korean fonts (locally installed, not distributed).
fonts={f.name for f in font_manager.fontManager.ttflist}; plt.rcParams.update({'font.family':next((f for f in ['NanumGothic','NanumSquare','UnDotum'] if f in fonts),'DejaVu Sans'),'axes.unicode_minus':False,'font.size':12,'figure.facecolor':'white','axes.facecolor':'white'})
names=wide.name.replace({'KG모빌리티플랫폼':'381970','엘브이엠씨홀딩스':'LVMC'})
fig,ax=plt.subplots(figsize=(8,5.6));
for i,row in wide.iterrows(): ax.plot([2023,2024,2025],[row.pbr_2023,row.pbr_2024,row.pbr_2025],marker='o',label=names[i],linewidth=1.9)
ax.axhline(1,color='black',linestyle='--',label='저PBR 기준 1배');ax.set(xticks=[2023,2024,2025],ylabel='연말 PBR (배)',xlabel='회계연도',title='2024년 저PBR 6개 기업은 2025년에도 모두 1배 미만');ax.legend(loc='upper left',ncol=2,fontsize=10);ax.grid(axis='y',alpha=.2);fig.text(.06,.012,'자료: 기존 공개 재무 요약표 소급 조회값, 7개 기업, 2023~2025년',fontsize=10);fig.tight_layout(rect=[0,.04,1,1]);fig.savefig(F/'fig17_fq5_pbr_transition.png',dpi=200);plt.close(fig)
fig,ax=plt.subplots(figsize=(8,5.5));
for i,row in wide.iterrows():
 xx=row.roe_2025; yy=row['return_2026-09-02']; ax.scatter(xx,yy,s=65,c='#347ba3' if row.low_2025 else '#b36a3e',marker='o' if row.low_2025 else 's'); ax.annotate(names[i],(xx,yy),xytext=(5,7 if i%2==0 else -14),textcoords='offset points',fontsize=10)
ax.axvline(0,color='gray',ls='--');ax.axhline(0,color='gray',ls=':');ax.set(xlabel='2025년 ROE (%)',ylabel='종가 수익률 (%)',title='2025년 저PBR 기업의 이후 주가 성과도 모두 음수',xlim=(-8,27),ylim=(-50,4));ax.grid(alpha=.18);from matplotlib.lines import Line2D
ax.legend(handles=[Line2D([0],[0],marker='o',color='none',markerfacecolor='#347ba3',markeredgecolor='#347ba3',label='PBR < 1'),Line2D([0],[0],marker='s',color='none',markerfacecolor='#b36a3e',markeredgecolor='#b36a3e',label='PBR ≥ 1')],loc='upper right');fig.text(.06,.012,'자료: 기존 재무 요약표 및 개인 주가, 7개 기업, 2026.04.29~09.02',fontsize=10);fig.tight_layout(rect=[0,.04,1,1]);fig.savefig(F/'fig18_fq5_roe_return.png',dpi=200);plt.close(fig)
for name in ['fq5_company_results','fq5_transitions','fq5_roe_transition_groups','fq5_return_groups','fq5_return_correlations','fq5_pbr_change_correlation','fq5_recent_summary']:
 print('\n'+name);print(load(name).to_string(index=False))
