import pandas as pd

def snap_analysis(activities: pd.DataFrame, age: pd.DataFrame) -> pd.DataFrame:
    #group by age group form send/tot * 100; open/tot*100;
    m=activities.merge(age,on='user_id')
    m['open']=np.where(activities['activity_type']=='open',activities['time_spent'],0)
    m['send']=np.where(activities['activity_type']=='send',activities['time_spent'],0)
    r=m.groupby(['age_bucket']).agg(
        op=('open','sum'),
        sd=('send','sum'),
        t=('time_spent','sum')
    ).reset_index()
    r['send_perc']=(r['sd']*100.0/r['t']).round(2)
    r['open_perc']=(r['op']*100.0/r['t']).round(2)
    return r[['age_bucket','send_perc','open_perc']]