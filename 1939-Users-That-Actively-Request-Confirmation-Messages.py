import pandas as pd

def find_requesting_users(signups: pd.DataFrame, confirmations: pd.DataFrame) -> pd.DataFrame:
    confirmations['time_stamp'] = pd.to_datetime(confirmations['time_stamp'])
    confirmations = confirmations.sort_values(['user_id', 'time_stamp'])

    confirmations['nt'] = confirmations.groupby('user_id')['time_stamp'].shift(1)

    con = confirmations.dropna(subset=['nt']).copy()
    con['d'] = (con['time_stamp'] - con['nt']).dt.total_seconds() / 3600

    con = con[(con['d'] <= 24) & (con['d'] > 0)]

    return pd.DataFrame({'user_id': con['user_id'].drop_duplicates()})