import pandas as pd

def binary_tree_nodes(tree: pd.DataFrame) -> pd.DataFrame:
    i=tree['P'].drop_duplicates()
    print(i)
    tree['Type']=np.where(tree['N'].isin(i),'Inner','Leaf')
    tree['Type']=np.where(tree['P'].isna(),'Root',tree['Type'])
    return (tree[['N','Type']]).sort_values(by='N')