import pandas as pd

def consecutive_available_seats(cinema: pd.DataFrame) -> pd.DataFrame:
    cinema=cinema[cinema['free']==1]
    cinema=cinema.sort_values(by='seat_id')
    cinema['r']=cinema['seat_id']-cinema['seat_id'].rank(method='first')
    r=cinema.groupby(['r']).agg(
        first_seat_id=('seat_id','min'),
        last_seat_id=('seat_id','max'),
        consecutive_seats_len=('seat_id','count')
    ).reset_index()
    r['r']=r['consecutive_seats_len'].rank(method='dense',ascending=False)
    res=r[r['r']==1]
    return (res[['first_seat_id','last_seat_id','consecutive_seats_len']]).sort_values(by='first_seat_id')