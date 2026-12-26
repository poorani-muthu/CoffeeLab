-- All windows use local time, inclusive start, exclusive end. Revenue stored in cents.
CREATE VIEW Trend AS
 SELECT shop Store,substr(dt,1,7) Period,count(distinct dt) DaysN,
 sum(lines) LineN,sum(qty) UnitN,sum(cents)/100.0 SalesN
 FROM raw GROUP BY shop,substr(dt,1,7) ORDER BY Period,Store;
CREATE VIEW Traffic AS
 SELECT shop Store,case when strftime('%w',dt) in ('0','6') then 'Weekend' else 'Weekday' end DayType,
 printf('%02d:00',hr) Clock,sum(lines) LineN,sum(qty) UnitN,sum(cents)/100.0 SalesN
 FROM raw GROUP BY 1,2,3 ORDER BY Clock,Store,DayType;
CREATE VIEW Menu AS
 SELECT shop Store,category Family,substr(dt,1,7) Period,sum(lines) LineN,sum(qty) UnitN,sum(cents)/100.0 SalesN
 FROM raw GROUP BY 1,2,3 ORDER BY SalesN DESC;
-- Compare every three-hour window starting from 06 through 18.
CREATE VIEW grid AS
 WITH RECURSIVE starts(h) AS (select 6 union all select h+1 from starts where h<18)
 SELECT shop,h,sum(case when dt<'2023-05-01' then lines else 0 end) train,
 sum(case when dt>='2023-05-01' then lines else 0 end) test
 FROM raw JOIN starts ON hr>=h AND hr<h+3 GROUP BY shop,h;
CREATE VIEW Validation AS
 WITH ranks AS (select *,row_number() over(partition by shop order by train desc,h) rn,
 max(test) over(partition by shop) best from grid),
 baseline AS (select 7 as h),
 totals AS (select shop,sum(lines) n from raw where dt>='2023-05-01' group by shop)
 SELECT r.shop Store,printf('%02d:00-%02d:00',r.h,r.h+3) Selected,
 printf('%02d:00-%02d:00',b.h,b.h+3) Reference,n TotalN,r.test HitN,g.test BaseN,
 r.best BestN,r.best-r.test MissN,r.test-g.test ChangeN
 FROM ranks r cross join baseline b join totals t on t.shop=r.shop
 join grid g on g.shop=r.shop and g.h=b.h WHERE r.rn=1 order by Store;
