import pandas as pd

def find_topic(keywords: pd.DataFrame, posts: pd.DataFrame) -> pd.DataFrame:

    posts['content'] = posts['content'].str.lower()
    keywords['word'] = keywords['word'].str.lower()

    df = posts.merge(keywords, how='cross')

    df = df[df.apply(lambda x: f' {x.word} ' in f' {x.content} ', axis=1)]

    df = df.groupby('post_id')['topic_id'].agg(
        lambda x: ','.join(map(str, sorted(set(x))))
    )

    return posts[['post_id']].merge(df, on='post_id', how='left').fillna('Ambiguous!').rename(columns={'topic_id': 'topic'})