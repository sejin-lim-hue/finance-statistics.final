from pathlib import Path
import argparse, hashlib, json, re, zipfile
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
P=Path(__file__).resolve().parents[1]; O=P/'data/processed'; F=P/'figures'
O.mkdir(parents=True,exist_ok=True); F.mkdir(exist_ok=True)
parser=argparse.ArgumentParser(); parser.add_argument('--input',required=True,help='daily_prices.csv or daily_prices.zip'); parser.add_argument('--save-events',action='store_true',help='optional local-only detailed event file'); args=parser.parse_args()
def save(x,n): x.to_csv(O/f'q4_{n}.csv',index=False,encoding='utf-8-sig',float_format='%.8f')
D=pd.read_csv(args.input,dtype={'code':str,'date':str}); D['date']=pd.to_datetime(D.date,format='%Y%m%d'); D['code']=D.code.str.zfill(6)
assert not D.duplicated(['code','date']).any()
raw=D.copy(); D=D[D.date.between('2025-05-28','2026-09-02')].copy(); dates=pd.DatetimeIndex(sorted(D.date.unique())); D['idx']=dates.get_indexer(D.date)
# Use name-based exclusions on all dates for codes that ever match in the selected period.
# No official security type is available; do not claim complete exclusion of funds or preferred shares.
bad_codes=D.loc[D.name_ko.str.contains(r'스팩|기업인수목적|리츠',regex=True,na=False),'code'].unique()
pre=D.copy(); D=D[~D.code.isin(bad_codes)&D.code.ne('052670')&D.market.isin(['KOSPI','KOSDAQ','KONEX'])&D.close_krw.gt(0)&D.volume.ge(0)].sort_values(['code','date']).reset_index(drop=True)
g=D.groupby('code',sort=False); D['ret']=100*(D.close_krw/g.close_krw.shift(1)-1); D.loc[D.idx-g.idx.shift(1)!=1,'ret']=np.nan
for h in (5,10,20): D[f'r{h}']=100*(g.close_krw.shift(-h)/D.close_krw-1); D.loc[g.idx.shift(-h)-D.idx!=h,f'r{h}']=np.nan
# A continuous 20-session path for the same sample at all horizons.
D['future_valid']=D.r20.notna(); D['extreme']=D.ret.abs().gt(30); D['extreme_window']=D['extreme'].iloc[::-1].groupby(D.code.iloc[::-1],sort=False).rolling(21,min_periods=21).max().reset_index(level=0,drop=True).reindex(D.index).fillna(1).astype(bool)
# Prior data coverage, trading volume and benchmarks.
K=pd.read_csv(O/'q4_kospi_input.csv'); K['date']=pd.to_datetime(K.date); K=K.drop_duplicates('date').sort_values('date'); assert K.close.gt(0).all()
Kdates=pd.DatetimeIndex(K.date); kpos=Kdates.get_indexer(dates); kc=K.set_index('date').close.reindex(dates)
for h in (5,10,20):
    bench=100*(kc.shift(-h)/kc-1); valid=np.r_[((kpos[h:]-kpos[:-h])==h)&(kpos[:-h]>=0)&(kpos[h:]>=0),np.zeros(h,dtype=bool)]; bench=bench.where(valid); D[f'k{h}']=D.date.map(bench)
coverage=pre.groupby('date').agg(n_stocks=('code','nunique'),zero_volume=('volume',lambda a:(a==0).sum())).reset_index(); coverage['kospi_available']=coverage.date.isin(K.date); save(coverage,'coverage')
input_path=Path(args.input)
if zipfile.is_zipfile(input_path):
    with zipfile.ZipFile(input_path) as z:
        members=[n for n in z.namelist() if n.endswith('.csv')]; assert len(members)==1; csv_hash=hashlib.sha256(z.read(members[0])).hexdigest()
else: csv_hash=hashlib.sha256(input_path.read_bytes()).hexdigest()
audit={'input_sha256':hashlib.sha256(input_path.read_bytes()).hexdigest(),'csv_sha256':csv_hash,'raw_rows':len(raw),'raw_codes':raw.code.nunique(),'raw_dates':raw.date.nunique(),'raw_start':str(raw.date.min().date()),'raw_end':str(raw.date.max().date()),'raw_zero_volume':int(raw.volume.eq(0).sum()),'period_rows':len(pre),'period_codes':pre.code.nunique(),'period_dates':len(dates),'excluded_name_codes':len(bad_codes),'excluded_rows':len(pre)-len(D),'clean_rows':len(D),'clean_codes':D.code.nunique(),'clean_zero_volume':int(D.volume.eq(0).sum()),'clean_extreme_returns':int(D.extreme.sum()),'kospi_matching_dates':int((kpos>=0).sum())}
save(pd.DataFrame({'code':bad_codes}),'excluded_codes')
# Calculate ratio using only previous k rows and require the previous k+1 calendar dates.
for k in (10,20,40):
    lag=g.volume.shift(1); gg=lag.groupby(D.code,sort=False); D[f'base{k}']=gg.rolling(k,min_periods=k).mean().reset_index(level=0,drop=True).reindex(D.index); D[f'med{k}']=gg.rolling(k,min_periods=k).median().reset_index(level=0,drop=True).reindex(D.index); D[f'cont{k}']=D.idx-g.idx.shift(k)==k

def classify(k=20,c=2,method='mean',first=True,robust=False,all_markets=True):
    b=D[f'base{k}' if method=='mean' else f'med{k}']; ratio=(D.volume/b).where(D[f'cont{k}']&b.gt(0)&D.volume.gt(0)); prev=ratio.groupby(D.code,sort=False).shift(1); prev=prev.where(D.idx-g.idx.shift(1)==1)
    eligible=ratio.notna()&prev.notna()&D.future_valid
    if robust: eligible &= ~D.extreme_window
    if not all_markets: eligible &= D.market.ne('KONEX')
    spike=ratio.gt(c); event=spike&(~prev.gt(c) if first else True); control=~spike
    X=D.loc[eligible&(event|control),['code','name_ko','market','date','ret','volume','r5','r10','r20','k5','k10','k20']].copy(); X['ratio']=ratio.loc[X.index]; X['group']=np.where(event.loc[X.index],'spike','normal'); return X,dict(eligible=int(eligible.sum()),repeated_excluded=int((eligible&spike&~event).sum()),events=int((eligible&event).sum()),controls=int((eligible&control).sum()))
def summarize(X):
    out=[]
    for h in (5,10,20):
        for gr,Y in X.groupby('group'):
            y=Y[f'r{h}']; z=Y[f'k{h}']; ex=(y-z).dropna(); out.append(dict(horizon=h,group=gr,n=len(y),stocks=Y.code.nunique(),mean=y.mean(),median=y.median(),positive_pct=100*y.gt(0).mean(),abs_mean=y.abs().mean(),q05=y.quantile(.05),q95=y.quantile(.95),kospi_n=len(ex),kospi_excess_mean=ex.mean(),kospi_excess_median=ex.median()))
    return pd.DataFrame(out)
def matched(X):
    out=[]; daily=[]
    for h in (5,10,20):
        # Same date and same market, so both groups share the same market environment.
        q=X.groupby(['date','market','group'])[f'r{h}'].mean().unstack(); q=q.dropna(); q['spread']=q.spike-q.normal; q=q.reset_index(); q['horizon']=h; daily.append(q)
        t=q.groupby('date').spread.mean(); out.append(dict(horizon=h,matched_dates=len(t),matched_date_market_cells=len(q),mean_spread=t.mean(),median_spread=t.median(),positive_day_pct=100*t.gt(0).mean()))
    return pd.DataFrame(out),pd.concat(daily,ignore_index=True)
X,counts=classify(); audit.update(counts); audit['analysis_codes']=X.code.nunique(); audit['event_dates']=X.loc[X.group.eq('spike'),'date'].nunique(); audit['event_start']=str(X.date.min().date()); audit['event_end']=str(X.date.max().date()); audit['spike_codes']=X.loc[X.group.eq('spike'),'code'].nunique()
(O/'q4_audit.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)); save(pd.DataFrame([audit]),'audit')
S=summarize(X); save(S,'summary'); M,MD=matched(X); save(M,'matched_summary'); save(MD,'matched_daily');
by=[]
for market,Y in X.groupby('market'):
    s=summarize(Y); s['market']=market; by.append(s)
save(pd.concat(by,ignore_index=True),'market_summary')
# Same-day price direction (descriptive, not a causal control).
X['direction']=np.select([X.ret.gt(0),X.ret.lt(0)],['up','down'],default='flat')
ss=[]
for direction,Y in X.groupby('direction'):
    s=summarize(Y); s['direction']=direction; ss.append(s)
save(pd.concat(ss,ignore_index=True),'direction_summary')
# Store event rows and date/market/group counts, not the full externally sourced history.
if args.save_events:
    X.loc[X.group.eq('spike')].to_csv(O/'q4_events.csv.gz',index=False,encoding='utf-8-sig',compression={'method':'gzip','mtime':0},float_format='%.8f')
save(X.groupby(['date','market','group']).size().rename('n').reset_index(),'daily_counts')
# Supplementary comparison to the literature: low-volume subset (ratio < 0.5), normal remainder, first spike.
low=X.copy(); low['group']=np.where(low.group.eq('spike'),'spike',np.where(low.ratio.lt(.5),'low','normal_mid')); save(summarize(low),'low_volume_summary')
configs=[('base',20,2,'mean',True,False,True)]+[(f'k{k}_c{c}',k,c,'mean',True,False,True) for k in (10,20,40) for c in (1.5,2,3) if (k,c)!=(20,2)]+[('median20',20,2,'median',True,False,True),('all_spikes',20,2,'mean',False,False,True),('no_extreme_path',20,2,'mean',True,True,True),('kospi_kosdaq_only',20,2,'mean',True,False,False)]
rows=[]
for label,k,c,method,first,robust,all_markets in configs:
    Y,ct=classify(k,c,method,first,robust,all_markets); sy=summarize(Y); my,_=matched(Y)
    for h in (5,10,20):
        a=sy[(sy.horizon==h)&sy.group.eq('spike')].iloc[0]; b=sy[(sy.horizon==h)&sy.group.eq('normal')].iloc[0]; m=my[my.horizon.eq(h)].iloc[0]; rows.append(dict(config=label,k=k,c=c,method=method,first_only=first,exclude_extreme_path=robust,include_konex=all_markets,horizon=h,events=a.n,controls=b.n,spike_mean=a['mean'],normal_mean=b['mean'],mean_spread=a['mean']-b['mean'],spike_median=a['median'],normal_median=b['median'],median_spread=a['median']-b['median'],matched_spread=m.mean_spread,spike_abs_mean=a.abs_mean,normal_abs_mean=b.abs_mean))
T=pd.DataFrame(rows); save(T,'sensitivity')
# Figures: Korean font when installed; fallback English labels to keep graph portable.
fonts={f.name for f in font_manager.fontManager.ttflist}; font=next((f for f in ['NanumGothic','NanumSquare','Noto Sans CJK KR','Malgun Gothic','AppleGothic'] if f in fonts),None)
if font: plt.rcParams['font.family']=font
plt.rcParams.update({'font.size':12,'axes.unicode_minus':False,'figure.facecolor':'white','axes.spines.top':False,'axes.spines.right':False})
def L(k,e): return k if font else e
fig,ax=plt.subplots(2,1,figsize=(8,7),layout='constrained'); hs=np.array([5,10,20]); x=np.arange(3)
for j,metric in enumerate(['mean','median']):
    for i,(gr,col,lab) in enumerate([('spike','#276b9b',L('거래량 급증일','Volume spike')),('normal','#a5adb5',L('일반 거래일','Normal day'))]):
        vals=S[S.group.eq(gr)].set_index('horizon').loc[hs,metric]; ax[j].bar(x+(.36*i-.18),vals,.36,color=col,label=lab)
    ax[j].axhline(0,color='black',lw=.8); ax[j].set_xticks(x,[f'{h}'+L('일',' days') for h in hs]); ax[j].set_ylabel(L('수익률 (%)','Return (%)')); ax[j].set_title(L('평균 누적수익률','Mean cumulative return') if j==0 else L('중앙값 누적수익률','Median cumulative return')); ax[j].legend(loc='best'); ax[j].grid(axis='y',alpha=.2)
fig.savefig(F/'fig07_q4_returns.png',dpi=200,facecolor='white'); plt.close(fig)
fig,ax=plt.subplots(2,1,figsize=(8,7),layout='constrained'); sub=T[(T.horizon==20)&T.config.isin(['base','k10_c2','k40_c2','k20_c1.5','k20_c3','median20','all_spikes','no_extreme_path','kospi_kosdaq_only'])].copy(); labs={'base':L('기본','Base'),'k10_c2':'k=10','k40_c2':'k=40','k20_c1.5':'c=1.5','k20_c3':'c=3','median20':L('중앙값 기준','Median base'),'all_spikes':L('연속 급증 포함','All spikes'),'no_extreme_path':L('극단 경로 제외','No extreme path'),'kospi_kosdaq_only':L('코넥스 제외','No KONEX')}
for a,metric,title in [(ax[0],'mean_spread',L('20일 평균 수익률 차이','20-day mean return spread')),(ax[1],'matched_spread',L('동일 날짜·시장 비교','Date/market-matched spread'))]:
    vals=sub[metric]; a.barh([labs[z] for z in sub.config],vals,color=np.where(vals>=0,'#276b9b','#b86b4b')); a.axvline(0,color='black',lw=.9); a.invert_yaxis(); a.set_xlabel(L('급증일 - 일반일 (%p)','Spike minus normal (pp)')); a.set_title(title); a.grid(axis='x',alpha=.2)
fig.savefig(F/'fig08_q4_sensitivity.png',dpi=200,facecolor='white'); plt.close(fig)
print(json.dumps(audit,ensure_ascii=False,indent=2)); print(S.to_string(index=False));print(M.to_string(index=False));print(T[T.horizon.eq(20)].to_string(index=False))
