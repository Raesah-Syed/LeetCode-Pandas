import pandas as pd

def analyze_products(product: pd.DataFrame, invoice: pd.DataFrame) -> pd.DataFrame:
    m=product.merge(invoice, on='product_id', how='left')
    g=m.groupby(['name']).agg(
        rest=('rest','sum'),
        paid=('paid','sum'),
        canceled=('canceled','sum'),
        refunded=('refunded','sum')
    ).reset_index()
    return g.sort_values(by='name')