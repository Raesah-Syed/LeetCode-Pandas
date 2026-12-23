import pandas as pd


def find_invalid_tweets(tweets: pd.DataFrame) -> pd.DataFrame:
    invalid = tweets[
        (tweets["content"].str.len() > 140)
        | (tweets["content"].str.count(r"@") > 3)
        | (tweets["content"].str.count(r"#") > 3)
    ]
    return invalid[["tweet_id"]].sort_values("tweet_id")