import pandas as pd

def find_winner(new_york: pd.DataFrame, california: pd.DataFrame) -> pd.DataFrame:
    n = (new_york['score'] >= 90).sum()
    c = (california['score'] >= 90).sum()
    
    if n > c:
        winner = 'New York University'
    elif c > n:
        winner = 'California University'
    else:
        winner = 'No Winner'
        
    return pd.DataFrame({'winner': [winner]})