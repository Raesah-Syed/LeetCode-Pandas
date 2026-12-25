import pandas as pd

def symmetric_pairs(coordinates: pd.DataFrame) -> pd.DataFrame:
    c = coordinates.merge(coordinates, how='cross')

    c = c[
        (c['X_x'] == c['Y_y']) &
        (c['Y_x'] == c['X_y'])
    ]

    c = c[
        (c['X_x'] < c['Y_x']) |
        (
            (c['X_x'] == c['Y_x']) &
            (c.index // len(coordinates) != c.index % len(coordinates))
        )
    ]

    return c[['X_x', 'Y_x']].drop_duplicates().rename(
        columns={'X_x': 'x', 'Y_x': 'y'}
    ).sort_values(['x', 'y']).reset_index(drop=True)