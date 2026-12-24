import pandas as pd

def find_cities(cities: pd.DataFrame) -> pd.DataFrame:
    return (cities.sort_values(['state', 'city'])
            .groupby('state')['city']
            .agg(', '.join)
            .reset_index(name='cities'))