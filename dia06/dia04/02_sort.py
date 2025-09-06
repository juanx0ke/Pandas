# %%
import pandas as pd

clientes = pd.read_csv("../archive/clientes.csv")

max_ponto = clientes["qtdePontos"].max()
filtro = clientes["qtdePontos"] == max_ponto
clientes[filtro]
# %%

top_5 =(clientes.sort_values(by="qtdePontos",ascending=False)
            .head(5)["idCliente"])
type(top_5)
# %%
clientes
# %%
brinquedo = pd.DataFrame({
    "nome": ["teo", "ana", "nah", "jose"],
    "idade": [32, 43, 35, 42],
    "salario": [2334, 5500, 7880, 7880],  # Adicionei um salário para "jose"
})
brinquedo

#%%
brinquedo.sort_values(by=["salario", "idade"],ascending=[False,True])
# %%
