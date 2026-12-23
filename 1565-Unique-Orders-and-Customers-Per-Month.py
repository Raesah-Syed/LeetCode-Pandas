import pandas as pd

def unique_orders_and_customers(orders: pd.DataFrame) -> pd.DataFrame:
    orders=orders[orders['invoice']>20]
    orders['order_date']=pd.to_datetime(orders['order_date'])
    orders['month']=orders['order_date'].dt.strftime('%Y-%m')
    r=orders.groupby(['month']).agg(
        order_count=('order_id','nunique'),
        customer_count=('customer_id','nunique')
    ).reset_index()
    return (r)