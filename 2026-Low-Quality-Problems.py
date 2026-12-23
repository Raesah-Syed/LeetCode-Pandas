import pandas as pd

def low_quality_problems(problems: pd.DataFrame) -> pd.DataFrame:
    problems['tot']=problems['likes']+problems['dislikes']
    problems['p']=(problems['likes']*100.0/problems['tot'])
    p=problems[problems['p']<60][['problem_id']].sort_values(by='problem_id')
    return (p)