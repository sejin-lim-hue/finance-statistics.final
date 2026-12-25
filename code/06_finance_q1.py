from pathlib import Path
import argparse, json, re, itertools
import numpy as np
import pandas as pd
from scipy.stats import pearsonr, spearmanr
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager

ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/'data/processed'
FIG=ROOT/'figures'
DATA.mkdir(parents=True,exist_ok=True); FIG.mkdir(exist_ok=True)

def save(df,name): df.to_csv(DATA/name,index=False,encoding='utf-8-sig')

def extract(html,finance,public):
    s=Path(html).read_text(encoding='utf-8'); m=list(re.finditer(r'const D\s*=\s*',s))[-1]
    d,_=json.JSONDecoder().raw_decode(s[m.end():]); codes={x['code'] for x in d['firms']}
    a=pd.DataFrame([dict(code=x['code'],name=x['name'],date=day,close=v) for x in d['firms'] for day,v in x['prices'].items()]); save(a,'fq1_personal_prices.csv')
    f=pd.read_csv(finance,dtype={'code':str}); f=f[f.code.isin(codes) & (f.frequency=='annual') & (f.is_estimate.astype(str).str.lower()=='false')]; save(f,'fq1_annual_finance.csv')
    p=pd.read_csv(public,dtype={'code':str,'date':str});p=p[p.code.isin(codes)].copy();p['date']=pd.to_datetime(p.date,format='%Y%m%d').dt.strftime('%Y-%m-%d');p=p.rename(columns={'name_ko':'public_name','close_krw':'raw_close'}); save(p[['code','public_name','date','raw_close']],'fq1_public_prices.csv')

def stats(a,col):
    x=a[col].to_numpy(); y=a['ret_pct'].to_numpy(); r=pearsonr(x,y).statistic; rho=spearmanr(x,y).statistic
    # Exhaustive two-sided permutation of returns; exploratory, assumes exchangeability.
    xc=x-x.mean(); yc=y-y.mean(); den=np.linalg.norm(xc)*np.linalg.norm(yc)
    vals=[abs(np.dot(xc,z)/den) for z in itertools.permutations(yc)]
    p=sum(v>=abs(r)-1e-12 for v in vals)/len(vals)
    med=np.median(x); hi=y[x>=med]; lo=y[x<med]
    return dict(n=len(a),pearson=r,spearman=rho,permutation_p=p,median_cut=med,high_n=len(hi),low_n=len(lo),high_mean=hi.mean(),low_mean=lo.mean(),spread=hi.mean()-lo.mean())

def run():
    f=pd.read_csv(DATA/'fq1_annual_finance.csv',dtype={'code':str}); p=pd.read_csv(DATA/'fq1_personal_prices.csv',dtype={'code':str}); q=pd.read_csv(DATA/'fq1_public_prices.csv',dtype={'code':str});
    assert not f.duplicated(['code','period_end']).any() and not p.duplicated(['code','date']).any() and not q.duplicated(['code','date']).any()
    f['year']=pd.to_datetime(f.period_end).dt.year
    f['calc_margin']=100*f.operating_profit_100m_krw/f.revenue_100m_krw
    wide=f.pivot(index=['code','name'],columns='year',values='operating_margin_pct').rename(columns={2023:'m23',2024:'m24',2025:'m25'}).reset_index();wide['delta']=wide.m25-wide.m24;wide['delta_prior']=wide.m24-wide.m23
    # Public raw prices: express prices before the known 5-to-1 reverse split in post-split units.
    q['adjusted_close']=q.raw_close*np.where((q.code=='000040') & (q.date<'2026-07-07'),5,1)
    def endpoints(frame,field,start,end):
        v=frame[frame.date.isin([start,end])].pivot(index='code',columns='date',values=field).reindex(columns=[start,end]);v.columns=['start_close','end_close'];a=wide.merge(v,on='code',how='inner').dropna(subset=['start_close','end_close']);a=a[a.start_close>0].copy();a['ret_pct']=100*(a.end_close/a.start_close-1);return a
    base=endpoints(p,'close','2026-04-29','2026-09-02'); adjusted=endpoints(q,'adjusted_close','2026-04-29','2026-09-02'); raw=endpoints(q,'raw_close','2026-04-29','2026-09-02');
    audit=base[['code','name','start_close','end_close','ret_pct']].merge(raw[['code','start_close','end_close','ret_pct']],on='code',suffixes=('_personal','_public_raw')).merge(adjusted[['code','ret_pct']].rename(columns={'ret_pct':'ret_pct_public_adjusted'}),on='code'); save(audit,'fq1_price_audit.csv'); assert np.allclose(base.ret_pct,adjusted.ret_pct)
    save(base,'fq1_company_results.csv');
    scenarios=[('baseline',base,'m25','delta'),('public_adjusted',adjusted,'m25','delta'),('public_raw_unadjusted_error',raw,'m25','delta'),('start_2026_04_01',endpoints(q,'adjusted_close','2026-04-01','2026-09-02'),'m25','delta'),('prior_fiscal_year_longer',endpoints(q,'adjusted_close','2025-05-28','2026-09-02'),'m24','delta_prior'),('exclude_KG_chemical',base[base.code!='001390'],'m25','delta'),('exclude_KR_motors',base[base.code!='000040'],'m25','delta'),('automakers_only',base[base.code.isin(['000270','003620','005380'])],'m25','delta')]
    rows=[]
    for label,a,l,d in scenarios:
        for field in ([l,d,'m24'] if label=='baseline' else [l,d]): rows.append(dict(scenario=label,metric=field,**stats(a,field)))
    summary=pd.DataFrame(rows);save(summary,'fq1_summary.csv')
    loo=pd.DataFrame([dict(excluded_code=x.code,excluded_name=x['name'],metric=c,**stats(base[base.code!=x.code],c)) for _,x in base.iterrows() for c in ['m25','delta']]); save(loo,'fq1_leave_one_out.csv')
    save(f[['code','name','period_end','operating_margin_pct','calc_margin']].assign(gap_pp=lambda x:x.operating_margin_pct-x.calc_margin),'fq1_margin_audit.csv')
    # End-date sensitivity only inside the original project end date.
    common=sorted(set.intersection(*[set(z.date) for _,z in p.groupby('code')]))
    dates=[d for d in common if '2026-04-29'<=d<='2026-09-02']; rolls=[]
    for d in dates[9:]:
        a=endpoints(p,'close',dates[0],d)
        rolls.append(dict(end_date=d,level_pearson=pearsonr(a.m25,a.ret_pct).statistic,change_pearson=pearsonr(a.delta,a.ret_pct).statistic))
    save(pd.DataFrame(rolls),'fq1_enddate_sensitivity.csv')
    fonts={v.name for v in font_manager.fontManager.ttflist}; plt.rcParams.update({'font.family':next((x for x in ['NanumGothic','NanumBarunGothic','Malgun Gothic','AppleGothic','Noto Sans CJK JP'] if x in fonts),'DejaVu Sans'),'axes.unicode_minus':False,'font.size':12,'axes.labelsize':12,'xtick.labelsize':12,'ytick.labelsize':12,'figure.facecolor':'white','axes.facecolor':'white'})
    short={'381970':'381970','900140':'LVMC','001390':'KG케미칼','000040':'KR모터스','000270':'기아','003620':'KG모빌리티','005380':'현대차'}
    fig,axs=plt.subplots(2,1,figsize=(8,8.7),layout='constrained');
    offsets={'m25':{'000040':(7,8),'000270':(7,6),'001390':(-8,10),'003620':(-8,-12),'005380':(7,-16),'381970':(7,-12),'900140':(7,8)},'delta':{'000040':(-8,8),'000270':(7,7),'001390':(8,10),'003620':(8,-12),'005380':(-8,-15),'381970':(-8,-14),'900140':(7,8)}}
    for ax,col,label in zip(axs,['m25','delta'],['2025년 영업이익률 (%)','2025년 - 2024년 영업이익률 (%p)']):
        x=base[col];y=base.ret_pct;coef=np.polyfit(x,y,1); xx=np.linspace(x.min(),x.max(),100); ax.plot(xx,np.polyval(coef,xx),ls='--',color='#32739a',lw=1.5);ax.scatter(x,y,c='#246a92',s=45,zorder=3);ax.axhline(y.mean(),ls=':',color='#777777',label='7개 기업 평균');
        for _,v in base.iterrows():
            dx,dy=offsets[col][v.code];ax.annotate(short[v.code],(v[col],v.ret_pct),xytext=(dx,dy),textcoords='offset points',fontsize=10,ha='right' if dx<0 else 'left')
        ax.set(xlabel=label,ylabel='가격수익률 (%)',title=f'Pearson r = {pearsonr(x,y).statistic:.3f}  |  Spearman ρ = {spearmanr(x,y).statistic:.3f}');ax.margins(x=.20,y=.22); ax.legend(loc='upper left',fontsize=10);ax.grid(alpha=.16)
    fig.suptitle('그림 9. 이익률 수준은 양의 관계, 개선폭은 음의 관계',fontsize=15);fig.savefig(FIG/'fig09_fq1_profitability.png',dpi=200,facecolor='white');plt.close(fig)
    fig,ax=plt.subplots(figsize=(8,5.8),layout='constrained'); names=[short[c] for c in base.code]; y=np.arange(len(names)); a=loo[loo.metric=='m25'].set_index('excluded_code').loc[base.code];b=loo[loo.metric=='delta'].set_index('excluded_code').loc[base.code];ax.scatter(a.pearson,y+.13,label='수준',color='#246a92');ax.scatter(b.pearson,y-.13,label='개선폭',color='#b75e34');ax.axvline(0,color='#777',lw=.8);ax.axvline(pearsonr(base.m25,base.ret_pct).statistic,color='#246a92',ls='--',alpha=.7);ax.axvline(pearsonr(base.delta,base.ret_pct).statistic,color='#b75e34',ls='--',alpha=.7);ax.set(yticks=y,yticklabels=names,xlabel='Pearson 상관계수',xlim=(-1,1),title='그림 10. 한 기업을 제외하면 상관계수가 달라진다');ax.legend(loc='upper right');ax.grid(axis='x',alpha=.2);fig.savefig(FIG/'fig10_fq1_leave_one_out.png',dpi=200,facecolor='white');plt.close(fig)
    print('Common personal dates:',len(dates), 'All personal rows:',len(p),'Public rows:',len(q),'Finance rows:',len(f));print(base.to_string(index=False));print(summary.to_string(index=False));print('LOO ranges:',loo.groupby('metric').pearson.agg(['min','max']));print('end sensitivity',pd.DataFrame(rolls).describe())
if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--html');parser.add_argument('--finance');parser.add_argument('--public');args=parser.parse_args();
    if any([args.html,args.finance,args.public]):
        if not all([args.html,args.finance,args.public]):parser.error('provide all three inputs')
        extract(args.html,args.finance,args.public)
    run()
