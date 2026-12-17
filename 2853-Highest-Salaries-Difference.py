import pandas as pd

def salaries_difference(salaries: pd.DataFrame) -> pd.DataFrame:
    m=salaries[salaries['department']=='Marketing'].sort_values(by='salary', ascending=False)[['salary']].iloc[0]
    e=salaries[salaries['department']=='Engineering'].sort_values(by='salary', ascending=False)[['salary']].iloc[0]
    return pd.DataFrame({'salary_difference':abs(e-m)})