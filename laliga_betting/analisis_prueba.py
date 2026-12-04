import sqlite3 as sql
import pandas as pd
import numpy as np
conexion=sql.connect("data/laliga.db")

df=pd.read_sql("SELECT * FROM partidos", conexion)
conexion.close()
print(len(df))
print(df.tail())

df["goles_totales"]=df["goles_local"]+df["goles_visitante"]
df["over_25"]=(df["goles_totales"]>2)

print(df.head())
print(df["over_25"].mean())

condiciones = [
    df["goles_local"]>df["goles_visitante"],
    df["goles_local"]==df["goles_visitante"],
    df["goles_local"]<df["goles_visitante"]
]

opciones=["1","X","2"]

df["resultado"]=np.select(condiciones,opciones,default="")

""" print(df["resultado"].value_counts(normalize=True)) """

goles_favor_local=df.groupby("local")["goles_local"].mean()
goles_contra_local=df.groupby("local")["goles_visitante"].mean()
""" print(f"{goles_favor_local.sort_values(ascending=False)}")
print(f"{goles_contra_local.sort_values(ascending=False)}")
 """
goles_favor_visitante=df.groupby("local")["goles_local"].mean()
goles_contra_visitante=df.groupby("local")["goles_visitante"].mean()
""" print(f"{goles_favor_visitante.sort_values(ascending=False)}")
print(f"{goles_contra_visitante.sort_values(ascending=False)}")
 """
fuerza_equipos=pd.DataFrame({
    "gf_local": goles_favor_local,
    "gc_local": goles_contra_local,
    "gf_visitante": goles_favor_visitante,
    "gc_visitante": goles_contra_visitante
})

print(fuerza_equipos.round(2))