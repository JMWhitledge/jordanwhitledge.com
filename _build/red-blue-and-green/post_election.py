"""Post-election windows for the 'sit out until things settle down' paragraph (Dec 2026).

Daily S&P 500 total return: ^GSPC closes plus Shiller monthly dividends (D/252 per day) before 1988, ^SP500TR from 1988
(same method as presidential_drawdowns_daily.json). T-bills from tb.txt (Damodaran), election-year rate.
Run:  python3 post_election.py <gspc.json> <sp500tr.json> <ie_data.xls>
  gspc.json:   https://query1.finance.yahoo.com/v8/finance/chart/%5EGSPC?period1=-631152000&period2=1767225600&interval=1d
  sp500tr.json https://query1.finance.yahoo.com/v8/finance/chart/%5ESP500TR?period1=567993600&period2=1767225600&interval=1d
  ie_data.xls: http://www.econ.yale.edu/~shiller/data/ie_data.xls   (needs: pip install xlrd)
Dec 2026 result: presidential elections 1952-2024, one year after: stocks up 13 of 19, beat T-bills 13 of 19;
2000 -19.8%; gains over 25% after 1960, 1988, 1996, 2012, 2020; all 12-month windows since 1953 up 78.8%.
Presidential + midterm combined: 31 of 37 up, median 15.6% (essay's earlier figure was 32 of 37, about 16%).
"""
import json, datetime as dt, bisect, sys, xlrd
def load(f):
    r=json.load(open(f))['chart']['result'][0]
    return [(dt.datetime.fromtimestamp(t,dt.UTC).date(),v) for t,v in zip(r['timestamp'],r['indicators'].get('adjclose',[{}])[0].get('adjclose') if False else r['indicators']['quote'][0]['close']) if v]
g=load(sys.argv[1]); t=load(sys.argv[2])
s=xlrd.open_workbook(sys.argv[3]).sheet_by_name('Data')
Dm={}
for i in range(8,s.nrows):
    row=s.row_values(i)
    if isinstance(row[0],float) and row[2]!='': y=int(row[0]); m=round((row[0]-y)*100); Dm[(y,m)]=row[2]
# pre-1988 TR
TR={}; acc=1.0; prev=None
for day,v in g:
    if day>=dt.date(1988,1,4): break
    if prev: acc*=(v+Dm[(day.year,day.month)]/252)/prev
    TR[day]=acc; prev=v
last=max(TR); t0=dict(t)
base=[x for x in t if x[0]>=last]
k=TR[last]/base[0][1]
for day,v in base: TR[day]=v*k
D=sorted(TR); V=[TR[x] for x in D]
tb={int(l.split(',')[0]):float(l.split(',')[1])/100 for l in open('tb.txt')}
ix=lambda day: bisect.bisect_left(D,day)
def eday(y):
    n=dt.date(y,11,1); m=n+dt.timedelta((0-n.weekday())%7); return m+dt.timedelta(1)
def stats(years,sell_off,label):
  out={}
  for lab,f in [('inaug',lambda y,e:dt.date(y+1,1,20)),('6m',lambda y,e:e+dt.timedelta(182)),('1y',lambda y,e:e+dt.timedelta(365))]:
    rows=[]
    for y in years:
        e=eday(y); i0=ix(e+dt.timedelta(sell_off)); i1=ix(f(y,e))
        if i1>=len(D): continue
        st=V[i1]/V[i0]-1; c=(1+tb[y])**((D[i1]-D[i0]).days/365)-1
        rows.append((y,st,c))
    out[lab]=rows
    ss=sorted(r[1] for r in rows); n=len(rows)
    print(f'{label} off{sell_off} {lab}: n={n} up {sum(r[1]>0 for r in rows)} beatTB {sum(r[1]>r[2] for r in rows)} median {100*(ss[n//2] if n%2 else (ss[n//2-1]+ss[n//2])/2):.1f}%')
  return out
for off in (0,1):
    stats(range(1952,2025,2),off,'all')
    o=stats(range(1952,2025,4),off,'pres')
    stats(range(1954,2025,4),off,'mid')
o=stats(range(1952,2025,4),1,'pres')
for y,st,c in o['1y']: print(y,'%+.1f vs tb %.1f'%(100*st,100*c))
print('2000 inaug',[ '%+.1f'%(100*r[1]) for r in o['inaug'] if r[0] in (2000,2008)])
i=ix(dt.date(1953,1,2));tot=up=0
while True:
    j=ix(D[i]+dt.timedelta(365))
    if j>=len(D):break
    tot+=1;up+=V[j]>V[i];i+=1
print('all 1y windows TR up %.1f%%'%(100*up/tot))
