import pandas as pd

def find_unrated_books(books: pd.DataFrame) -> pd.DataFrame:
    return books[books['rating'].isna()][['book_id','title','author','published_year']].sort_values(by=['book_id'])