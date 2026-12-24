import pandas as pd

def count_passengers_in_bus(buses: pd.DataFrame, passengers: pd.DataFrame) -> pd.DataFrame:
    m=passengers.merge(buses, how='cross')
    m=m[m['arrival_time_x']<=m['arrival_time_y']]
    m['r']=m.groupby(['passenger_id'])['arrival_time_y'].rank(method='first')
    m=m[m['r']==1]
    r=m.groupby(['bus_id'])['passenger_id'].nunique().reset_index(name='passengers_cnt')
    res=buses.merge(r, on='bus_id', how='left')[['bus_id','passengers_cnt']]
    res['passengers_cnt']=res['passengers_cnt'].fillna(0)
    return res.sort_values(by='bus_id')