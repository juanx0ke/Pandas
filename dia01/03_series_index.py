# %%
import pandas as pd

idades = [
    32, 38, 30, 30, 31,
    35, 25, 29, 31, 37,
    27, 23, 36, 33, 39,
]

series_idades = pd.Series(idades)
series_idades


# %%

idades[0]
series_idades[0]


# %%
series_idades[-1]

# %%

series_idades = series_idades.sort_values()
series_idades

series_idades[0]

# %%
series_idades.iloc[0]
# %%
series_idades.iloc[-1]
# %%
series_idades.iloc[:3]
# %%
series_idades[::-1]
# %%

idades = [
    32, 38, 30, 30, 31,
    35, 25, 29, 31, 37,
    27, 23, 36, 33, 39,
]

nomes = [
    "Juan", "Maria", "José", "Leandro", "Gabriel",
    "Nah", "Fer", "Julia", "matheus", "Nanda",
    "Naty", "Isa", "Luiza", "Ana", "Ana",
]

series_idades = pd.Series(idades)
series_nomes = pd.Series(nomes)


#%%
df = pd.DataFrame()
df["idades"] = series_idades
df["nomes"] = series_nomes
df


# %%
df.iloc[0]["nomes"]
# %%
df.iloc[-1]["nomes"]

# %%
