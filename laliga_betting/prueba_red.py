import requests as r
import pandas as pd
import sqlite3 as sql

respuesta=r.get("https://raw.githubusercontent.com/openfootball/football.json/master/2024-25/es.1.json")

datos=respuesta.json()
filas=[]
for partido in datos["matches"]:
    if "ft" in partido["score"]:
        filas.append({"fecha":partido["date"],
                      "local":partido["team1"],
                      "visitante":partido["team2"],
                      "goles_local":partido["score"]["ft"][0],
                      "goles_visitante":partido["score"]["ft"][1]
                      })
    
df=pd.DataFrame(filas)

pd.set_option("display.max_rows",None)
print(df)

conexion=sql.connect("data/laliga.db")
df.to_sql("partidos", conexion, if_exists="replace",index=False)
conexion.close()