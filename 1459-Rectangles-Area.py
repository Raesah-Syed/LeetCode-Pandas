import pandas as pd

def rectangles_area(points: pd.DataFrame) -> pd.DataFrame:
    m=points.merge(points, how='cross', suffixes=('1','2'))
    m=m[(m['id1']!=m['id2']) & (m['id1']<m['id2'])]
    m['AREA']=abs(m['x_value2']-m['x_value1']) * abs(m['y_value2']-m['y_value1'])
    m=m[m['AREA']!=0]
    return m[['id1','id2','AREA']].rename(columns={'id1':'P1','id2':'P2'}).sort_values(by=['AREA','P1','P2'],ascending=[False,True,True])