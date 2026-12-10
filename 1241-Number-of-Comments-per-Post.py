import pandas as pd

def count_comments(submissions: pd.DataFrame) -> pd.DataFrame:
    posts=submissions[submissions['parent_id'].isna()][['sub_id']].drop_duplicates()
    sub=submissions[~submissions['parent_id'].isna()].drop_duplicates()

    r=sub.merge(posts, right_on='sub_id',left_on='parent_id',how='right')
    res=r.groupby(['sub_id_y'])['sub_id_x'].nunique().reset_index(name='number_of_comments')
    return (res.rename(columns={
        'sub_id_y':'post_id'
    })).sort_values(by='post_id')