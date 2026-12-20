"""Measure risk once per order, using only inputs available at order placement."""
from pathlib import Path
import sys,json,sqlite3
import pandas as pd
import numpy as np
from scipy.stats import chi2_contingency
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder,StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score,brier_score_loss

here=Path(__file__).resolve().parent
out=here/'results'
out.mkdir(exist_ok=True)
fields={'Order Id':'id','Order Item Id':'item','Order Region':'region','Shipping Mode':'mode',
'Delivery Status':'status','Late_delivery_risk':'late','Category Name':'category',
'Customer Segment':'segment','order date (DateOrders)':'placed','Order Item Quantity':'units',
'Order Item Total':'amount','Order Profit Per Order':'profit'}
d=pd.read_csv(Path(sys.argv[1])/'DataCoSupplyChainDataset.csv',encoding='latin1',usecols=list(fields)).rename(columns=fields)
assert d['item'].is_unique and not d.isna().any().any()
d.region=d.region.str.split().str.join(' ')
d.placed=pd.to_datetime(d.placed,format='%m/%d/%Y %H:%M')
assert (d.groupby('id')[['region','mode','segment','placed','status','late']].nunique()==1).all().all()
assert d.late.eq(d.status.eq('Late delivery')).all()
db=sqlite3.connect(':memory:')
d.to_sql('lines',db,index=False)
db.executescript((here/'sql/analysis.sql').read_text())
def query(name):
    return pd.read_sql('SELECT * FROM '+name,db)
x=query('shipments').sort_values('placed').reset_index(drop=True)
assert x.id.is_unique and len(x)==d[d.status!='Shipping canceled'].id.nunique()
lanes=query('lanes')
assert lanes.orders.sum()==len(x)
modes=x.groupby('mode').late.agg(['size','mean','sum'])
print(modes)
chi,p,df,_=chi2_contingency(pd.crosstab(x['mode'],x.late))
# Split in time. Leave seven days to allow the latest training labels to mature.
x.placed=pd.to_datetime(x.placed)
cut=x.placed.iloc[int(.8*len(x))]
train=x[x.placed<cut-pd.Timedelta(days=7)]
test=x[x.placed>=cut]
def evaluate(cats,nums):
    enc=ColumnTransformer([('cat',OneHotEncoder(handle_unknown='ignore'),cats),('num',StandardScaler(),nums)])
    model=make_pipeline(enc,LogisticRegression(max_iter=500))
    model.fit(train,train.late)
    preds=model.predict_proba(test)[:,1]
    return roc_auc_score(test.late,preds),brier_score_loss(test.late,preds)
auc,brier=evaluate(['mode','region','segment'],['units','amount'])
base,base_brier=evaluate(['mode'],[])
summary=dict(rows=len(d),all_orders=d.id.nunique(),orders=len(x),late=x.late.mean(),delays=int(x.late.sum()),
             chi=chi,df=int(df),p=p,cramers_v=np.sqrt(chi/len(x)),auc=auc,brier=brier,base=base,
             base_brier=base_brier,train=len(train),test=len(test),cut=str(cut),loss=lanes.loss.sum(),
             negative=int(((x.profit<0)&(x.late==1)).sum()))
print(summary)
print(x[['units','amount','late']].corr())
print(lanes.groupby('region').sum(numeric_only=True).nlargest(3,'delayed'))
for name,frame in [('lanes',lanes),('categories',query('category_rates')),('modes',modes.reset_index()),
                   ('correlations',x[['units','amount','late']].corr().reset_index())]:
    frame.to_csv(out/(name+'.csv'),index=False)
(out/'summary.json').write_text(json.dumps(summary,indent=2))
db.close()
