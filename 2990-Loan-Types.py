import pandas as pd

def loan_types(loans: pd.DataFrame) -> pd.DataFrame:
    loans=loans[(loans['loan_type']=='Mortgage') | (loans['loan_type']=='Refinance')]
    l=loans.groupby(['user_id'])['loan_type'].nunique().reset_index()
    r=l[l['loan_type']>=2]
    return r[['user_id']].sort_values(by=['user_id'])