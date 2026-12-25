from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
ROOT=Path(__file__).resolve().parents[1]; D=ROOT/'data/processed'; F=ROOT/'figures'
e=pd.read_csv(D/'fq2_events_input.csv',dtype={'code':str});p=pd.read_csv(D/'fq2_prices_input.csv',dtype={'code':str});k=pd.read_csv(D/'fq2_kospi_input.csv')
assert not p.duplicated(['code','date']).any() and not k.date.duplicated().any()
# Split factor applied only prior to first changed post-suspension quote; no event windows cross the boundary for KR Motors.
kr=p[p.code.eq('000040')].sort_values('date'); resume=kr.loc[(kr.date>='2026-07-07') & (kr.raw_close>600),'date'].min();print('KR adjusted cutoff (observed resume):',resume)
p['close']=p.raw_close.astype(float);p.loc[p.code.eq('000040') & (p.date<resume),'close']*=5
w=p.pivot(index='date',columns='code',values='close').sort_index();m=k.set_index('date').close.sort_index();assert w.index.equals(m.index)
r=w.pct_change(fill_method=None)*100; rm=m.pct_change(fill_method=None)*100
assert np.allclose(rm.iloc[1:],k.set_index('date').kospi_return.reindex(rm.index).iloc[1:],atol=1e-7)
assert w.notna().all().all()
# No missing dates filled; full -10...+10 window requires preceding close and all dates within endpoint.
def paths_for(mode='base',h=10):
    rows=[]; audit=[]
    for _,a in e.iterrows():
        date=a.event
        if mode=='all_same': date=a.announcement
        if mode=='uncertain_next' and a.id in ['000040_2026Q1','001390_2026Q1','001390_2026Q2']: date=w.index[w.index.get_loc(a.announcement)+1]
        ix=w.index.get_loc(date)
        ok=(ix>=11 and ix+h<len(w))
        audit.append(dict(id=a.id,event=date,full=ok,reason='' if ok else '사건창이 분석기간 밖으로 나감'))
        if not ok: continue
        sel=w.index[ix-10:ix+h+1]; rr=r.loc[sel,a.code]; mm=rm.loc[sel]; ar=rr-mm
        if ar.isna().any(): raise ValueError('missing returns')
        for j,dt in enumerate(sel):
            rows.append(dict(id=a.id,code=a.code,name=a['name'],quarter=a.quarter,event=date,date=dt,tau=j-10,stock_return=rr.loc[dt],market_return=mm.loc[dt],ar=ar.loc[dt],car=ar.iloc[:j+1].sum(),raw_cum=rr.iloc[:j+1].sum(),post_car=ar.iloc[10:j+1].sum() if j>=10 else np.nan))
    return pd.DataFrame(rows),pd.DataFrame(audit)
def summarize(x,tol=2):
    out=[]
    for id,g in x.groupby('id'):
        a=e.set_index('id').loc[id];z=g.set_index('tau'); h=int(z.index.max()); init=z.loc[0,'ar']; end=z.loc[h,'post_car']; post=end-init
        # earliest k with at least 3 later observations and all subsequent CARs within tol of final value
        st=next((i for i in range(h-2) if (z.loc[i:h,'post_car']-end).abs().max()<=tol),None)
        out.append(dict(id=id,name=a['name'],quarter=a.quarter,event=g.event.iloc[0],pre_car=z.loc[-1,'car'],ar0=init,car_0_5=z.loc[5,'post_car'],car_0_end=end,car_full=z.loc[h,'car'],post_1_end=post,raw_0_end=z.loc[0:h,'stock_return'].sum(),settle_day=st,direction='미미' if abs(init)<.5 or abs(post)<.5 else ('지속' if init*post>0 else '반전'),estimate_verified=a.estimate_verified,surprise=(a.actual-a.estimate)/abs(a.estimate)*100 if pd.notna(a.estimate) and a.estimate!=0 else np.nan))
    return pd.DataFrame(out)
def save(df,n): df.to_csv(D/f'fq2_{n}.csv',index=False,encoding='utf-8-sig')
x,audit=paths_for(); b=summarize(x);save(x,'event_paths');save(audit,'coverage');save(b,'event_results')
mean=x.groupby('tau').agg(n=('id','size'),mean_car=('car','mean'),median_car=('car','median'),mean_ar=('ar','mean'),mean_post_car=('post_car','mean'),mean_raw_cum=('raw_cum','mean')).reset_index();save(mean,'mean_path')
s=[]
for mode,h,tol in [('base',10,1),('base',10,2),('base',10,3),('base',5,2),('all_same',10,2),('uncertain_next',10,2)]:
    y,au=paths_for(mode,h);z=summarize(y,tol); s.append(dict(mode=mode,h=h,tol=tol,n=len(z),mean_ar0=z.ar0.mean(),mean_car_0_end=z.car_0_end.mean(),median_car_0_end=z.car_0_end.median(),mean_raw_0_end=z.raw_0_end.mean(),settled=z.settle_day.notna().sum(),continuation=z.direction.eq('지속').sum(),reversal=z.direction.eq('반전').sum(),small=z.direction.eq('미미').sum()))
s=pd.DataFrame(s);save(s,'sensitivity')
# Compare same events under alternative benchmark raw (sum of raw daily returns, not compounded)
# leave one firm out, no test because windows overlap and n small
loo=[]
for code in e.code.unique():
    z=b[~b.id.str.startswith(code)];loo.append(dict(excluded=code,n=len(z),mean_ar0=z.ar0.mean(),mean_car_0_10=z.car_0_end.mean()))
save(pd.DataFrame(loo),'leave_one_firm_out')
print(audit.to_string(index=False));print(b.to_string(index=False));print(s.to_string(index=False));print(mean[mean.tau.isin([-10,-1,0,5,10])].to_string(index=False));print('loo',loo)
font='NanumGothic' if 'NanumGothic' in {f.name for f in font_manager.fontManager.ttflist} else 'DejaVu Sans';plt.rcParams.update({'font.family':font,'axes.unicode_minus':False,'font.size':12,'figure.facecolor':'white'})
fig,ax=plt.subplots(figsize=(8,5),dpi=200)
for id,g in x.groupby('id'): ax.plot(g.tau,g.car,color='#b5bdc5',alpha=.65,lw=.9)
ax.plot(mean.tau,mean.mean_car,color='#135e91',lw=2.6,label='평균 CAR');ax.plot(mean.tau,mean.median_car,color='#b76336',lw=1.8,ls='--',label='중앙값 CAR');ax.axvline(0,color='#555',ls=':',label='발표 반응일');ax.axhline(0,color='#888',lw=.8);ax.set(xlabel='사건 상대 거래일',ylabel='누적 초과수익률 (%p)',title='실적 발표 전후 누적 초과수익률 경로');ax.legend();ax.grid(alpha=.16);fig.tight_layout();fig.savefig(F/'fig11_fq2_event_path.png',facecolor='white');plt.close(fig)
fig,ax=plt.subplots(figsize=(8,6),dpi=200);b2=b.sort_values('car_0_end');labels=b2.name+' '+b2.quarter;idx=np.arange(len(b2));ax.barh(idx-.17,b2.ar0,height=.32,label='D0 초과수익률',color='#7aa7c5');ax.barh(idx+.17,b2.car_0_end,height=.32,label='D0~D+10 CAR',color='#195e91');ax.set_yticks(idx,labels);ax.axvline(0,color='#666',lw=.8);ax.set(xlabel='초과수익률 (% 또는 %p)',title='발표 당일과 이후 10거래일의 반응 비교');ax.legend();ax.grid(axis='x',alpha=.16);fig.tight_layout();fig.savefig(F/'fig12_fq2_event_compare.png',facecolor='white');plt.close(fig)
