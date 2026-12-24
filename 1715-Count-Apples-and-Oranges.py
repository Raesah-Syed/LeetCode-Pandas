import pandas as pd

def count_apples_and_oranges(boxes: pd.DataFrame, chests: pd.DataFrame) -> pd.DataFrame:
    m=boxes.merge(chests, on='chest_id', how='left')
    m['apple_count_y']=m['apple_count_y'].fillna(0)
    m['orange_count_y']=m['orange_count_y'].fillna(0)
    m['apple_count']=m['apple_count_x']+m['apple_count_y']
    m['orange_count']=m['orange_count_x']+m['orange_count_y']
    return pd.DataFrame({
    'apple_count': [m['apple_count'].sum()],
    'orange_count': [m['orange_count'].sum()],
})