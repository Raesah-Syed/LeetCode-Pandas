import pandas as pd

def peak_calling_hours(calls: pd.DataFrame) -> pd.DataFrame:
    calls['call_time']=pd.to_datetime(calls['call_time'])
    calls['peak_calling_hour']=calls['call_time'].dt.hour
    c=calls.groupby(['city','peak_calling_hour'])['caller_id'].count().reset_index(name='number_of_calls')
    c['r']= c.groupby(['city'])['number_of_calls'].rank(method='dense',ascending=False)
    c=c[c['r']==1]
    return c[['city', 'peak_calling_hour', 'number_of_calls']].sort_values(
    by=['peak_calling_hour', 'city'], 
    ascending=[False, False]
)