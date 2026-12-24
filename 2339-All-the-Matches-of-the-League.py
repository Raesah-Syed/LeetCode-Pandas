import pandas as pd

def find_all_matches(teams: pd.DataFrame) -> pd.DataFrame:
    m=teams.merge(teams, how='cross')
    r=m[m['team_name_x']!=m['team_name_y']]
    return r.rename(columns={'team_name_x':'home_team','team_name_y':'away_team'})