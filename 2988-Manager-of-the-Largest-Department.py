import pandas as pd

def find_manager(employees: pd.DataFrame) -> pd.DataFrame:
    m=employees.groupby(['dep_id'])['emp_name'].count().reset_index(name='c')
    m['r']=m['c'].rank(method='dense', ascending=False)
    m=m[m['r']==1]
    r=employees[(employees['dep_id'].isin(m['dep_id'])) & (employees['position']=='Manager')]
    return (r[['emp_name','dep_id']]).rename(columns={'emp_name':'manager_name'}).sort_values(by='dep_id')