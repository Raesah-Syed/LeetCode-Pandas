import pandas as pd

def count_rich_customers(store: pd.DataFrame) -> pd.DataFrame:
    c=store[store['amount']>500]
    return pd.DataFrame({'rich_count':c[['customer_id']].nunique()})