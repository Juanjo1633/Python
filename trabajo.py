import pandas as pd
import matplotlib.pyplot as plt

'''df = pd.read_csv("personas.csv")
print(df)

#Filtra Bogota
print("#############")
bogota = df[df["Ciudad"] == "Bogotá"]
print(bogota)

#Filtra Salario Mayor a 2000000
print("################")
altos = df[df["Salario"] > 2000000]
print(altos)

#Filtra Ciudad Medellin y Edad mayor a 21
print("##################")
filtro = df[(df["Ciudad"] == "Medellín") & (df["Edad"] > 21)]
print(filtro)

# Seleccionar columnas
print("#######################")
print(df[["Nombre", "Salario"]])

plt.bar(df["Nombre"], df["Salario"])
plt.title("Salarios por persona")
plt.xlabel("Nombre")
plt.ylabel("Salario")

plt.xticks(rotation=90)
plt.show()
#Promedio
print("####################")
promedio = df.groupby("Ciudad")["Salario"].mean()
print(promedio)'''

df = pd.read_csv("dataset_ciberseg_ofensiva_sintetico - dataset_ciberseg_ofensiva_sintetico.csv")
#print(df)
#print(df.head(10))
#print(df.tail())
#print(df[df["cvss_score"] > 8])
#print(df.groupby("os_family")["cvss_score"].mean())
print(df.groupby("asset_id")["cvss_score"].mean().sort_values(ascending=False))




