import pandas as pd

def orders_above_average(orders_details: pd.DataFrame) -> pd.DataFrame:
    o=orders_details.groupby('order_id').agg(
        n=('quantity','sum'),
        d=('product_id','count'),
        m=('quantity','max')
    ).reset_index()
    o['avg']=(o['n']*1.0/o['d']).round(2)
    mp=o['avg'].max()
    r=o[o['m']>mp]
    return r[['order_id']]