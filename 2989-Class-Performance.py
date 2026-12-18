import pandas as pd

def class_performance(scores: pd.DataFrame) -> pd.DataFrame:
    scores['tot']=scores['assignment1']+scores['assignment2']+scores['assignment3']
    h=scores['tot'].max()
    l=scores['tot'].min()
    return pd.DataFrame({'difference_in_score':[h-l]})
