# %%
import pandas as pd
import numpy as np

df = pd.read_csv("../archive/clientes.csv")
df.head()
# %%

df["qtdePontos"] = df["qtdePontos"] + 100
df.head()
# %%

nova_coluna = []
for i in df["qtdePontos"]:
    nova_coluna.append(i+100)
nova_coluna
# %%

df["emailTwitch"] = df["flEmail"] + df["flTwitch"]
df.head()
# %%

df ["qtdeSocial"] = df["flEmail"]	+ df ["flTwitch"] + df["flYouTube"] +	df["flBlueSky"]	+ df["flInstagram"]
df
# %%
df ["todas"] = df["flEmail"]	* df ["flTwitch"] * df["flYouTube"] *	df["flBlueSky"]	* df["flInstagram"]
df
# %%
df["qtdePontos"].describe
# %%
df["logPontos"] = np.log(df["qtdePontos"] + 1)
df["logPontos"].describe()

# %%
import matplotlib.pyplot as plt # type: ignore

plt.grid(True)
plt.hist(df["logPontos"])
plt.show()

# %%
