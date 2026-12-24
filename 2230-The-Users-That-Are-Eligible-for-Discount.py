import pandas as pd
from datetime import datetime

def find_valid_users(purchases: pd.DataFrame, start_date: datetime, end_date: datetime, min_amount: int) -> pd.DataFrame:
    purchases['time_stamp']=pd.to_datetime(purchases['time_stamp']).dt.normalize()
    p=purchases[(purchases['time_stamp']>=start_date) & (purchases['time_stamp']<end_date) & (purchases['amount']>=min_amount)]
    return p[['user_id']].drop_duplicates().sort_values(by='user_id')