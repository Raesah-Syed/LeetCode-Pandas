import pandas as pd

def find_unique_email_domains(emails: pd.DataFrame) -> pd.DataFrame:
    em=emails[emails['email'].str.contains(r'.com')]
    em['email_domain'] = em['email'].str.extract(r'@(.+)$')
    m=em.groupby(['email_domain'])['id'].count().reset_index(name='count')
    return (m).sort_values(by='email_domain')