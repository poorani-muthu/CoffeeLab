"""Optional raw workbook import: python case/extract.py "Coffee Shop Sales.xlsx" """
import openpyxl,csv,gzip,sys,hashlib
from pathlib import Path
from decimal import Decimal
from collections import defaultdict
source=Path(sys.argv[1])
w=openpyxl.load_workbook(source,read_only=True,data_only=True)
it=w['Transactions'].values
head=next(it)
groups=defaultdict(lambda:[0,0,0]);ids=set()
for row in it:
 x=dict(zip(head,row));i=x['transaction_id']
 if not isinstance(i,int):continue
 if i in ids:raise ValueError('duplicate id')
 ids.add(i)
 units=x['transaction_qty'];price=Decimal(str(x['unit_price']))*100
 if units<=0 or price<=0 or int(price)!=price:raise ValueError('quantity or price')
 g=groups[x['transaction_date'].date().isoformat(),x['store_location'],x['transaction_time'].hour,x['product_category']]
 g[0]+=1;g[1]+=units;g[2]+=units*int(price)
if len(ids)!=149116 or sum(v[2] for v in groups.values())!=69881233:raise ValueError('Expected Maven first half 2023')
with gzip.open(Path(__file__).with_name('hourly.csv.gz'),'wt',encoding='utf8',newline='') as f:
 c=csv.writer(f);c.writerow(['dt','shop','hr','category','lines','qty','cents'])
 for k in sorted(groups):c.writerow([*k,*groups[k]])
print(len(ids),len(groups),hashlib.sha256(source.read_bytes()).hexdigest())
