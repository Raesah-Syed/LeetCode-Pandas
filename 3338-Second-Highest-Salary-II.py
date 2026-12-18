import pandas as pd

def find_second_highest_salary(employees: pd.DataFrame) -> pd.DataFrame:
    employees['r']=employees.groupby(['dept'])['salary'].rank(method='dense', ascending=False)
    emp=employees[employees['r']==2][['emp_id','dept']]
    return emp.sort_values(by='emp_id')