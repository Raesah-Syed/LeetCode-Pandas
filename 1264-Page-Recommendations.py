import pandas as pd

def page_recommendations(friendship: pd.DataFrame, likes: pd.DataFrame) -> pd.DataFrame:
    fr=friendship[(friendship['user1_id']==1) | (friendship['user2_id']==1)]
    fr['f']=np.where(fr['user1_id']==1, fr['user2_id'],fr['user1_id'])
    rp=likes[likes['user_id']==1]['page_id'].drop_duplicates()
    pg=likes[~likes['page_id'].isin(rp)]
    print(pg)
    m=pg.merge(fr, left_on='user_id', right_on='f')
    return m[['page_id']].drop_duplicates().rename(columns={'page_id':'recommended_page'})