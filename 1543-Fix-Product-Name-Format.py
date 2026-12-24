import pandas as pd

def fix_name_format(sales: pd.DataFrame) -> pd.DataFrame:
    sales['product_name']=sales['product_name'].str.strip().str.lower()
    sales['sale_date']=pd.to_datetime(sales['sale_date']).dt.strftime('%Y-%m')
    s=sales.groupby(['product_name','sale_date'])['sale_id'].count().reset_index(name='total')
    return s.sort_values(by=['product_name','sale_date'])