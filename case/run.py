import sqlite3,csv,gzip,json
from pathlib import Path
base=Path(__file__).resolve().parent
db=sqlite3.connect(':memory:')
db.row_factory=sqlite3.Row
db.execute('CREATE TABLE raw(dt text,shop text,hr integer,category text,lines integer,qty integer,cents integer,primary key(dt,shop,hr,category))')
with gzip.open(base/'hourly.csv.gz','rt',encoding='utf8') as f:
 c=csv.reader(f);next(c);db.executemany('insert into raw values(?,?,?,?,?,?,?)',c)
db.executescript((base/'coffee.sql').read_text())
def check(ok,label):
 if not ok:raise ValueError(label)
 print('PASS',label)
for query,n in [('count(*)',30789),('sum(lines)',149116),('sum(qty)',214470),('sum(cents)',69881233),('count(distinct shop)',3),('count(distinct dt)',181),('count(distinct category)',9),('min(dt)','2023-01-01'),('max(dt)','2023-06-30')]:
 check(db.execute('select '+query+' from raw').fetchone()[0]==n,query)
data={}
for t in ['Trend','Traffic','Menu','Validation']:
 rows=[dict(r) for r in db.execute('select * from '+t)]
 if t!='Validation':
  check(sum(r['LineN'] for r in rows)==149116 and sum(round(r['SalesN']*100) for r in rows)==69881233,t+' totals')
 else:
  check(len(rows)==3 and sum(r['TotalN'] for r in rows)==68879,'Test sample')
  check(all(r['BestN']>=max(r['HitN'],r['BaseN']) for r in rows),'Upper bound')
 checkfile=base/'outputs'/(t+'.csv')
 with checkfile.open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
 data[t]=rows
check(sum(r['DaysN'] for r in data['Trend'])==543,'Store days')
check(db.execute('select count(*) from grid').fetchone()[0]==39,'All windows')
model=base/'powerbi/CoffeeLab.SemanticModel/model.bim'
if model.exists():
 for t in json.loads(model.read_text(encoding='utf8'))['model']['tables']:
  e=t['partitions'][0]['source']['expression']
  rows=[json.loads('['+l.strip().rstrip(',')[1:-1]+']') for l in e[2:-4]]
  check(rows==[list(r.values()) for r in data[t['name']]],t['name']+' Power BI match')
data['grid']=[dict(r) for r in db.execute('select * from grid order by shop,h')]
html=(base/'template.html').read_text(encoding='utf8').replace('__DATA__',json.dumps(data))
(base.parent/'docs/index.html').write_text(html,encoding='utf8')
