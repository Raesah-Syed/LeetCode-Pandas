import pandas as pd

def find_latest_salaries(salary: pd.DataFrame) -> pd.DataFrame:
    salary['r']=salary.groupby(['emp_id'])['salary'].rank(method='dense',ascending=False)
    s=salary[salary['r']==1]
    return (s[['emp_id','firstname','lastname','salary','department_id']].sort_values(by='emp_id'))