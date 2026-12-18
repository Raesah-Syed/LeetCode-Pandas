import pandas as pd

def count_occurrences(spotify: pd.DataFrame) -> pd.DataFrame:
    sp=spotify.groupby(['artist'])['id'].count().reset_index(name='occurrences')
    return sp.sort_values(by=['occurrences','artist'], ascending=[False,True])