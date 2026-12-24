import pandas as pd

def find_expensive_cities(listings: pd.DataFrame) -> pd.DataFrame:
    l = listings['price'].mean()
    x=listings.groupby(['city'])['price'].mean().reset_index()
    r=x[x['price']>l]
    return r[['city']].sort_values(by='city')