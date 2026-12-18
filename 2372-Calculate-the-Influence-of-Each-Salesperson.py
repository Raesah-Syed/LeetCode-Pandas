import pandas as pd

def calculate_influence(salesperson: pd.DataFrame, customer: pd.DataFrame, sales: pd.DataFrame) -> pd.DataFrame:
    m=customer.merge(sales, on='customer_id')
    r=salesperson.merge(m, on='salesperson_id', how='left')
    r['price']=r['price'].fillna(0)
    res=r.groupby(['salesperson_id','name'])['price'].sum().reset_index(name='total')
    return res[['salesperson_id','name','total']]