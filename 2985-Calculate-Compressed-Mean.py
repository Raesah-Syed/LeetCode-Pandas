import pandas as pd

def compressed_mean(orders: pd.DataFrame) -> pd.DataFrame:
    o=(sum(orders['item_count']*orders['order_occurrences'])*1.0/sum(orders['order_occurrences'])).round(2)
    return pd.DataFrame({'average_items_per_order':[o]})