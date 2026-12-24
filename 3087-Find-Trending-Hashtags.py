import pandas as pd


def find_trending_hashtags(tweets: pd.DataFrame) -> pd.DataFrame:
    dates = pd.to_datetime(tweets['tweet_date'])
    feb = tweets[(dates >= '2024-02-01') & (dates < '2024-03-01')].copy()
    feb['hashtag'] = feb['tweet'].str.extract(r'(#\w+)')
    result = (
        feb.dropna(subset=['hashtag'])
        .groupby('hashtag', as_index=False)
        .size()
        .rename(columns={'size': 'hashtag_count'})
        .sort_values(by=['hashtag_count', 'hashtag'], ascending=[False, False])
        .head(3)
    )

    return result