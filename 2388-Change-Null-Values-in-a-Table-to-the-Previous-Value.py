import pandas as pd


def change_null_values(coffee_shop: pd.DataFrame) -> pd.DataFrame:
    coffee_shop["drink"] = coffee_shop["drink"].ffill()
    return coffee_shop