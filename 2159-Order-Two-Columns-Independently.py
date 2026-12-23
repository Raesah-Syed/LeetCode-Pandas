import pandas as pd

def order_two_columns(data: pd.DataFrame) -> pd.DataFrame:
    f = data.sort_values(by='first_col').reset_index(drop=True)['first_col']
    s = data.sort_values(by='second_col', ascending=False).reset_index(drop=True)['second_col']
    return pd.DataFrame({"first_col": f, "second_col": s})