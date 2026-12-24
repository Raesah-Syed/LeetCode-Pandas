import pandas as pd

def get_total_distance(users: pd.DataFrame, rides: pd.DataFrame) -> pd.DataFrame:
    m=users.merge(rides, on='user_id',how='left')
    g=m.groupby(['user_id','name'])['distance'].sum().reset_index(name='traveled distance')
    return g