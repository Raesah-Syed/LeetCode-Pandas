import pandas as pd

def find_candidates(candidates: pd.DataFrame) -> pd.DataFrame:
    cand=candidates[candidates['skill'].isin(['Python','Tableau','PostgreSQL'])]
    ca=cand.groupby(['candidate_id'])['skill'].count().reset_index()
    ca=ca[ca['skill']==3]
    return ca[['candidate_id']].sort_values(by=['candidate_id'])