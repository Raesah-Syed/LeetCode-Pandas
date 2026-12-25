import pandas as pd
def eval_expression(variables: pd.DataFrame, expressions: pd.DataFrame) -> pd.DataFrame:
    e = expressions.merge(variables, left_on='left_operand', right_on='name')
    r = e.merge(variables, left_on='right_operand', right_on='name', suffixes=('_x', '_y'))

    r['value'] = np.where(
    r['operator'] == '<', r['value_x'] < r['value_y'],
    np.where(
        r['operator'] == '>', r['value_x'] > r['value_y'],
        r['value_x'] == r['value_y']
    )
).astype(str)
    r['value']=r['value'].str.lower()
    return r[['left_operand', 'operator', 'right_operand', 'value']]