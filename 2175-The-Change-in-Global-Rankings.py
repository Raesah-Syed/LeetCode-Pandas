import pandas as pd

def global_ratings_change(team_points: pd.DataFrame, points_change: pd.DataFrame) -> pd.DataFrame:
    team_points = team_points.sort_values(by=['points', 'name'], ascending=[False, True])
    team_points['r'] = team_points['points'].rank(method='first', ascending=False)

    m = team_points.merge(points_change, on='team_id')
    m['fp'] = m['points'] + m['points_change']

    m = m.sort_values(by=['fp', 'name'], ascending=[False, True])
    m['r'] = m['fp'].rank(method='first', ascending=False)

    g = m.merge(team_points[['team_id', 'r']], on='team_id', suffixes=('', '_old'))
    g['rank_diff']=(g['r_old']-g['r']).astype(int)

    return g[['team_id', 'name', 'rank_diff']]