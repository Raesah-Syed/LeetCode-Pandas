import pandas as pd

def recent_three_orders(customers: pd.DataFrame, orders: pd.DataFrame) -> pd.DataFrame:
    m=orders.merge(customers, on='customer_id')[['name','customer_id','order_id','order_date']]
    m['order_date_dt'] = pd.to_datetime(m['order_date'])
    m=m.sort_values(by=['name','order_date'], ascending=[True,False])
    m['r']=m.groupby(['name','customer_id'])['order_date'].rank(method='first', ascending=False)

    c=m[m['r']<=3]
    return c[['name','customer_id','order_id','order_date']].sort_values(by=['name','customer_id','order_date'], ascending=[True,True,False]).rename(columns={'name':'customer_name'})



