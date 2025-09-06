# %%

import pandas as pd


# %%

brinquedo = pd.DataFrame(
    {
        "nome": ["teo", "nah", "ana"],
        "idade": [32,35,14],
        "uf" : ["sp", "pr", "rj"],
    }
)

filtro = brinquedo["idade"] >= 18

brinquedo[filtro]

# %%

df = pd.read_csv("../archive/transacoes.csv")
df.head()

# %%

# valores maiores que 50
filtro = df["qtdePontos"] >=50
df[filtro]

# %%

# valores entre 50 a 100
filtro = (df["qtdePontos"] >=50) & (df["qtdePontos"] <=100)
filtro
df[filtro]

# %%

filtro = (df["qtdePontos"] == 1) & (df["qtdePontos"] == 100) | (df["dtCriacao"] >= '2025-01-01')

df[filtro]
# %%
