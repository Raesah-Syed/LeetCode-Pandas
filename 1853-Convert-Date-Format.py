import pandas as pd

def convert_date_format(days: pd.DataFrame) -> pd.DataFrame:
    d = pd.to_datetime(days['day'])
    return pd.DataFrame({'day': d.dt.day_name() + ', ' + d.dt.month_name() + ' ' + d.dt.day.astype(str) + ', ' + d.dt.year.astype(str)})