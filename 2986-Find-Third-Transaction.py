import pandas as pd

def find_third_transaction(transactions: pd.DataFrame) -> pd.DataFrame:
    transactions=transactions.sort_values(by=['user_id','transaction_date'])
    transactions['fs']=transactions.groupby('user_id')['spend'].shift(1)
    transactions['ss']=transactions.groupby('user_id')['spend'].shift(2)
    transactions['r']=transactions.groupby(['user_id'])['transaction_date'].rank(method='first')
    tr=transactions[(transactions['r']==3) & (transactions['ss']<transactions['spend']) & (transactions['fs']<transactions['spend'])]
    return (tr[['user_id','spend','transaction_date']].rename(columns={'spend':'third_transaction_spend', 'transaction_date':'third_transaction_date'}))