import pandas as pd

def find_active_users(users: pd.DataFrame) -> pd.DataFrame:
    users['created_at']=pd.to_datetime(users['created_at'])
    users=users.sort_values(by=['user_id','created_at'])
    users['sdp']=users['created_at']+pd.Timedelta(days=7)
    users['np']=users.groupby('user_id')['created_at'].shift(-1)
    res=users[~users['np'].isna()]
    res=res[res['np']<=res['sdp']]
    return (res[['user_id']].drop_duplicates())