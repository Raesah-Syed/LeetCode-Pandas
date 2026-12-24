import pandas as pd

def form_bond(elements: pd.DataFrame) -> pd.DataFrame:
    m=elements[elements['type']=='Metal'][['symbol']]
    nm=elements[elements['type']=='Nonmetal'][['symbol']]
    r=m.merge(nm, how='cross')
    return r.rename(columns={'symbol_x':'metal','symbol_y':'nonmetal'})