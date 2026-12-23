import pandas as pd

def find_second_day_signups(emails: pd.DataFrame, texts: pd.DataFrame) -> pd.DataFrame:
    r=emails.merge(texts, on='email_id')
    r['signup_date'] = pd.to_datetime(r['signup_date']).dt.normalize()
    r['action_date'] = pd.to_datetime(r['action_date']).dt.normalize()
    x= r[(r['signup_date'] + pd.Timedelta(days=1)==r['action_date']) & (r['signup_action']=='Verified')]
    return (x[['user_id']]).sort_values(by='user_id')