import pandas as pd

def apples_oranges(sales: pd.DataFrame) -> pd.DataFrame:
    sales['sold_num']=np.where(sales['fruit']=='oranges',-sales['sold_num'],sales['sold_num'])
    s=sales.groupby(['sale_date'])['sold_num'].sum().reset_index(name='diff')
    return (s).sort_values(by=['sale_date'])