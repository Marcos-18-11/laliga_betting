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



# print(fuerza_equipos.round(2))

media_liga_local=df["goles_local"].mean()
media_liga_visitante=df["goles_visitante"].mean()

def predecir_goles(local,visitante):
    gf_loc=fuerza_equipos.loc[local,"gf_local"]
    gc_loc=fuerza_equipos.loc[local,"gc_local"]
    
    
    gf_vis=fuerza_equipos.loc[visitante,"gf_visitante"]
    gc_vis=fuerza_equipos.loc[visitante,"gc_visitante"]
    
    ataque_local=gf_loc/media_liga_local
    debilidad_visitante=gc_vis/media_liga_local
    
    ataque_visitante=gf_vis / media_liga_visitante
    debilidad_local=gc_loc/ media_liga_visitante
    
    esperados_local=ataque_local*debilidad_visitante*media_liga_local
    esperados_visitante=ataque_visitante*debilidad_local*media_liga_visitante
    
    print(f"{local} vs {visitante}")
    print(f"Goles esperados local: {esperados_local:.2f}")
    print(f"Goles esperados visitante: {esperados_visitante:.2f}")
    
    
print(predecir_goles("Real Madrid CF","Getafe CF"))