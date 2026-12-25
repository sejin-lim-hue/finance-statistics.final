from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from matplotlib import font_manager
from scipy.stats import hypergeom

ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/'data/processed'; FIG=ROOT/'figures'
DATA.mkdir(parents=True,exist_ok=True); FIG.mkdir(exist_ok=True)
for f in ['NanumGothic','Noto Sans CJK KR','Malgun Gothic','AppleGothic']:
    if f in {p.name for p in font_manager.fontManager.ttflist}:
        plt.rcParams['font.family']=f; break
else: print('Warning: install a Korean font to display labels correctly.')
plt.rcParams.update({'axes.unicode_minus':False,'font.size':12,'figure.facecolor':'white'})
x=pd.read_csv(DATA/'q1_endpoint_mktcap_audit.csv',dtype={'code':str,'archive_code':str})
assert not x.duplicated(['date','code']).any()
assert x.mktcap_new_100mn.gt(0).all()
# Industry-labelled KOSPI/KOSDAQ securities; exclude identifiable SPAC/REIT and previously flagged 052670.
# Sector absence is a proxy, not a verified security-type classification.
x['included']=x.sector.notna() & x.market.isin(['KOSPI','KOSDAQ']) & ~x.name.str.contains(r'스팩|기업인수목적|리츠(?:우|\d+)?$',regex=True) & x.code.ne('052670')
x['old_valid']=x.mktcap_old_100mn.gt(0)
x['changed']=x.old_valid & x.mktcap_old_100mn.ne(x.mktcap_new_100mn)
audit=x.groupby('date').agg(rows=('code','size'),old_valid=('old_valid','sum'),new_valid=('mktcap_new_100mn','count'),changed=('changed','sum'),included=('included','sum')).reset_index();audit['recovered']=audit.new_valid-audit.old_valid

def save(df,name): df.to_csv(DATA/name,index=False,encoding='utf-8-sig')
save(audit,'q1_audit_summary.csv')

def ranks(d):
    d=d.sort_values(['mktcap_new_100mn','code'],ascending=[False,True]).copy()
    d['rank']=np.arange(1,len(d)+1);return d

a,b=[ranks(d) for _,d in x[x.included].groupby('date',sort=True)]
cols=['code','name','sector','mktcap_new_100mn','rank']
full=a[cols].merge(b[cols],on='code',how='outer',suffixes=('_start','_end'),indicator=True)
full['top_start']=full.rank_start.le(30);full['top_end']=full.rank_end.le(30)
full['top_status']=np.select([full.top_start & full.top_end,full.top_start,full.top_end],['retained','exit','entry'],default='other')
save(full,'q1_stock_ranks.csv'); save(full[full.top_status.ne('other')].sort_values(['rank_end','rank_start']),'q1_top30.csv')
common=full[full._merge.eq('both')].copy()
for t in ['start','end']:
    common=common.sort_values(['mktcap_new_100mn_'+t,'code'],ascending=[False,True]);common['common_rank_'+t]=np.arange(1,len(common)+1)
common['signed_move']=common.common_rank_start-common.common_rank_end
common['absolute_move']=common.signed_move.abs()
save(common,'q1_common_ranks.csv')
mob=common.groupby('sector_start').agg(n=('code','size'),mean_abs_move=('absolute_move','mean'),mean_signed_move=('signed_move','mean')).reset_index().sort_values('mean_abs_move',ascending=False)
save(mob,'q1_sector_mobility.csv')

def sector_ranks(s):
    s=s.reset_index().rename(columns={s.index.name or 'index':'sector'});s=s.sort_values(['cap','sector'],ascending=[False,True]);s['rank']=np.arange(1,len(s)+1);return s

def sect_pair(s0,s1):
    z=sector_ranks(s0).merge(sector_ranks(s1),on='sector',how='outer',suffixes=('_start','_end'));z['change']=z.rank_start-z.rank_end;return z
allsect=sect_pair(a.groupby('sector').mktcap_new_100mn.sum().to_frame('cap'),b.groupby('sector').mktcap_new_100mn.sum().to_frame('cap'))
commsect=sect_pair(common.groupby('sector_start').mktcap_new_100mn_start.sum().to_frame('cap').rename_axis('sector'),common.groupby('sector_start').mktcap_new_100mn_end.sum().to_frame('cap').rename_axis('sector'))
sens=allsect.merge(commsect,on='sector',how='outer',suffixes=('_all','_common'));save(sens,'q1_sector_sensitivity.csv')
dynamic=sect_pair(common.groupby('sector_start').mktcap_new_100mn_start.sum().to_frame('cap').rename_axis('sector'),common.groupby('sector_end').mktcap_new_100mn_end.sum().to_frame('cap').rename_axis('sector'))
fixed_compare=dynamic.merge(commsect,on='sector',how='outer',suffixes=('_dynamic','_fixed'));save(fixed_compare,'q1_classification_sensitivity.csv')
ret=int((full.top_start & full.top_end).sum()); eligible=int(a.head(30).code.isin(b.code).sum()); n=len(b); k=len(common); common_ret=int((common.common_rank_start.le(30)&common.common_rank_end.le(30)).sum())
base=pd.DataFrame([{'sample':'date-specific','n_start':len(a),'n_end':n,'eligible_start_top':eligible,'retained':ret,'expected_random':30*eligible/n,'p_random_ge_observed':hypergeom.sf(ret-1,n,eligible,30)}, {'sample':'common','n_start':k,'n_end':k,'eligible_start_top':30,'retained':common_ret,'expected_random':900/k,'p_random_ge_observed':hypergeom.sf(common_ret-1,k,30,30)}]);save(base,'q1_baseline.csv')
print(audit.to_string(index=False));print(base.to_string(index=False));print('common',k,'start only',len(a)-k,'end only',len(b)-k,'sector changes',sum(common.sector_start.ne(common.sector_end)));print('mobility (n>=5)');print(mob[mob.n.ge(5)].head(10).to_string(index=False));print(sens.loc[sens.sector.isin(['전기장비','철강','화학','자동차','자동차부품','복합기업'])].to_string(index=False))
fig,ax=plt.subplots(figsize=(8,5)); vals=[ret,30*eligible/n,common_ret,900/k]; bars=ax.bar(['실제\n날짜별 표본','무작위\n날짜별 표본','실제\n공통 표본','무작위\n공통 표본'],vals,color=['#38678e','#b5bdc6','#38678e','#b5bdc6']);ax.bar_label(bars,labels=[f'{v:.0f}' if i%2==0 else f'{v:.2f}' for i,v in enumerate(vals)],padding=4);ax.set_ylim(0,30);ax.set_ylabel('TOP 30 유지 종목 수 (개)');ax.set_title('TOP 30 유지 종목은 무작위 기준보다 많았다');ax.spines[['top','right']].set_visible(False);fig.text(.5,.025,f'수업 아카이브 | 2024-03-27 ~ 2026-09-02 | 날짜별 {len(a):,}/{len(b):,}개, 공통 {k:,}개',ha='center',fontsize=10);fig.tight_layout(rect=[0,.07,1,1]);fig.savefig(FIG/'fig01_q1_top30.png',dpi=200);plt.close(fig)
# Figure 2: sector mobility, show only sectors with >= 5 observations, full CSV retained.
v=mob[mob.n.ge(5)].head(10).sort_values('mean_abs_move');fig,ax=plt.subplots(figsize=(8,6));bars=ax.barh([f'{s} ({n})' for s,n in zip(v.sector_start,v.n)],v.mean_abs_move,color='#38678e');ax.bar_label(bars,fmt='%.1f',padding=3,fontsize=10);ax.set_xlim(0,v.mean_abs_move.max()*1.2);ax.set_xlabel('평균 절대 순위 이동 (등)');ax.set_title('공통 표본에서 전기장비의 순위 이동이 컸다');ax.spines[['top','right']].set_visible(False);fig.text(.5,.02,f'수업 아카이브 | 2024-03-27 ~ 2026-09-02 | 공통 {k:,}개 | 업종 n≥5, 상위 10개',ha='center',fontsize=10);fig.tight_layout(rect=[0,.06,1,1]);fig.savefig(FIG/'fig02_q1_mobility.png',dpi=200);plt.close(fig)
