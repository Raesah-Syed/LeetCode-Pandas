import pandas as pd

def drop_specific_orders(orders: pd.DataFrame) -> pd.DataFrame:
    oo=orders[orders['order_type']==0][['customer_id','order_id']].drop_duplicates()
    r1=orders[~(orders['customer_id'].isin(oo['customer_id'])) & (orders['order_type']==1)]
    r2=orders[orders['order_id'].isin(oo['order_id'])]
    r=pd.concat([r1,r2])
    return r