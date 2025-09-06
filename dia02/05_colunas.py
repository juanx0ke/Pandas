# %%

import pandas as pd

df = pd.read_csv("../archive/transacao_produto.csv")
df
# %%

df.shape
# %%

df.info(memory_usage="deep")
# %%

df.dtypes
# %%

renamed_columns ={
    "qtdeProduto" : 'qtProduto'
    

}

df.rename(columns= renamed_columns, inplace=True)
df
# %%

df[["idProduto"]]
# %%

colunas = list(df.columns)
colunas.sort()
colunas
df = df[colunas]

# %%



