import pandas as pd

def last_used_time(bikes: pd.DataFrame) -> pd.DataFrame:
    bikes=bikes.sort_values(by=['bike_number','end_time'], ascending=[False,False])
    bikes['r']=bikes.groupby(['bike_number'])['end_time'].rank(method='first',ascending=False)
    b=bikes[bikes['r']==1]
    return b[['bike_number','end_time']].sort_values(by='end_time', ascending=False)