import pandas as pd

def create_bar_chart(sessions: pd.DataFrame) -> pd.DataFrame:
    sessions['15 or more']=np.where((sessions['duration']/60).round(2)>15, 1, 0)
    sessions['[10-15>']=np.where(((sessions['duration']/60).round(2)>=10) & ((sessions['duration']/60).round(2)<=15) , 1, 0)
    sessions['[5-10>']=np.where(((sessions['duration']/60).round(2)>=5) & ((sessions['duration']/60).round(2)<=10) , 1, 0)
    sessions['[0-5>']=np.where(((sessions['duration']/60).round(2)<=5) , 1, 0)
    r=sessions.melt(
        value_vars=['15 or more','[10-15>','[5-10>','[0-5>'],
        var_name='bin',
        value_name='total'
    )
    r=r.groupby(['bin'])['total'].sum().reset_index()
    return r