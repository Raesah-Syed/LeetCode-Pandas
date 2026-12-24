import pandas as pd

def find_overlapping_shifts(employee_shifts: pd.DataFrame) -> pd.DataFrame:
    m=employee_shifts.merge(employee_shifts, how='cross', suffixes=('','_y'))
    m=m[m['employee_id']==m['employee_id_y']]
    r=m[(m['start_time_y']<m['end_time']) & (m['start_time_y']>m['start_time'])]
    g= r.groupby(['employee_id'])['employee_id_y'].count().reset_index(name='overlapping_shifts')
    return (g).sort_values(by=['employee_id'])