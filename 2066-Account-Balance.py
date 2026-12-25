import pandas as pd

def account_balance(transactions: pd.DataFrame) -> pd.DataFrame:
    transactions['amount']=np.where(transactions['type']=='Withdraw', -transactions['amount'],transactions['amount'])
    transactions=transactions.sort_values(by=['account_id','day'])
    transactions['balance']=transactions.groupby(['account_id'])['amount'].cumsum()
    return (transactions[['account_id','day','balance']]).sort_values(by=['account_id','day'])