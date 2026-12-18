import pandas as pd

def weather_type(countries: pd.DataFrame, weather: pd.DataFrame) -> pd.DataFrame:
    weather['day']=pd.to_datetime(weather['day'])
    weather=weather[(weather['day']>='2019-11-01') & (weather['day']<='2019-11-30')]
    weather=weather.groupby(['country_id'])['weather_state'].mean().reset_index()
    weather['weather_type']=np.where(weather['weather_state']<=15,'Cold','Warm')
    weather['weather_type']=np.where(weather['weather_state']>=25,'Hot',weather['weather_type'])
    w=weather.merge(countries, on='country_id')
    return w[['country_name','weather_type']]