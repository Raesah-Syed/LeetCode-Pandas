import pandas as pd

def process_team_standings(season_stats: pd.DataFrame) -> pd.DataFrame:
    season_stats['points']=season_stats['wins']*3+season_stats['draws']*1
    season_stats['goal_diff']=season_stats['goals_for']-season_stats['goals_against']
    r=season_stats.groupby(['season_id','team_id','team_name']).agg(
        points=('points','sum'),
        goal_difference=('goal_diff','sum')
    ).reset_index()
    r = r.sort_values(
    ['season_id', 'points', 'goal_difference', 'team_name'],
    ascending=[True, False, False, True]
)
    r['position'] = r.groupby('season_id').cumcount() + 1
    return r[['season_id','team_id','team_name','points','goal_difference','position']].sort_values(by=['season_id','position','team_name'])