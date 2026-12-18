import pandas as pd

def count_experiments(experiments: pd.DataFrame) -> pd.DataFrame:
    pl=pd.DataFrame({'platform':['Android','IOS','Web']})
    en=pd.DataFrame({'experiment_name':['Reading','Sports','Programming']})
    m=pl.merge(en, how='cross')

    res=m.merge(experiments, on='experiment_name', how='left',suffixes=('','_y'))
    res['c']=np.where(res['platform']==res['platform_y'],1,0)
    r=res.groupby(['platform','experiment_name'])['c'].sum().reset_index(name='num_experiments')
    return(r)