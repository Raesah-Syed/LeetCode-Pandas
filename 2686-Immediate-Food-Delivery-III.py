import pandas as pd

def immediate_delivery(delivery: pd.DataFrame) -> pd.DataFrame:
    delivery['c']=np.where(delivery['order_date']==delivery['customer_pref_delivery_date'],1,0)
    m=delivery.groupby(['order_date']).agg(n=('c','sum'), d=('c','count')).reset_index()
    m['immediate_percentage']=((m['n']*100.0)/m['d']).round(2)
    return (m[['order_date','immediate_percentage']]).sort_values(by='order_date')