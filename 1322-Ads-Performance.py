import pandas as pd

def ads_performance(ads: pd.DataFrame) -> pd.DataFrame:
    ads['n']=np.where(ads['action']=='Clicked',1,0)
    ads['d']=np.where(ads['action']!='Ignored',1,0)
    ads=ads.groupby(['ad_id']).agg(
        n=('n','sum'),
        d=('d','sum')
    ).reset_index()
    ads['ctr']=np.where(ads['d']==0,0,(ads['n']*100.0/ads['d']).round(2))
    return ads[['ad_id','ctr']].sort_values(by=['ctr','ad_id'], ascending=[False,True])
