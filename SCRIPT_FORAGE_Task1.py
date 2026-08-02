#Importamos para ubicarnos y colocamos todo en la misma carpeta para trabajar.
import os
import pandas as pd

carpeta_actual = r"C:\Users\USUARIO\Desktop\FORAGE\Data Science - British Airways\Tarea 1"

ruta_archivo = os.path.join(
    carpeta_actual,
    "British Airways Summer Schedule Dataset - Forage Data Science Task 1.xlsx",
)

df = pd.read_excel(ruta_archivo)

#Mostramos las 3 primeras filas y la información general de las tablas del excel.

print("¡Archivo cargado con éxito! Las columnas son:")
print(df.columns)

print("--- Primeras filas de la tabla ---")
print(df.head(3))

print("\n Información de las columnas")
df.info()

#Empezamos con la función para colocar dentro de la tabla 2x2

def clasificar_vuelo(fila):
    hora = fila["FLIGHT_TIME"].hour #Solo guarda el valor nnumérico en esa hora
    es_largo=fila["HAUL"] == "LONG" #Analiza en la columna, si es LARGO entra se convierte en TRUE, sino en FALSE
    es_pico= 6 <= hora <= 10 #Pues entre las 6 y 10 am se considera hora pico

    if es_largo and es_pico:
        return "Long-haul Peak"
    elif es_largo and not es_pico:
        return  "Long-haul Off-Peak"
    elif not es_largo and es_pico:
        return "Short-haul Peak"
    else:
        return "Short-haul Off-Peak"

df["FLIGHT_GROUP"]=df.apply(clasificar_vuelo, axis=1) #Nos indica fila por fila y lo guardamos en una nueva columna FLIGHT_GROUP
print(df[["HAUL", "FLIGHT_TIME", "FLIGHT_GROUP"]].head(5))


#Pasajeros = PAX 
#Agrupamos las columnas elegibles en base al tier que nos da el ejercicio
columnas_tier = [
    "FIRST_CLASS_SEATS",
    "BUSINESS_CLASS_SEATS",
    "ECONOMY_SEATS",
    "TIER1_ELIGIBLE_PAX",
    "TIER2_ELIGIBLE_PAX",
    "TIER3_ELIGIBLE_PAX",
]


resumen_salas=(
    df.groupby("FLIGHT_GROUP")[columnas_tier].sum().reset_index()
)

#Cramos una columna extra que agrupe la suma total de pasajeros y porcentajes de cada tier

resumen_salas["TOTAL_PASAJEROS_AVION"] = resumen_salas[
    ["FIRST_CLASS_SEATS", "BUSINESS_CLASS_SEATS", "ECONOMY_SEATS"]
].sum(axis=1)

#Calculamos el % real respecto al total del avión
resumen_salas["TIER1_%"] = (
    resumen_salas["TIER1_ELIGIBLE_PAX"]
    / resumen_salas["TOTAL_PASAJEROS_AVION"]
    * 100
).round(2)

resumen_salas["TIER2_%"] = (
    resumen_salas["TIER2_ELIGIBLE_PAX"]
    / resumen_salas["TOTAL_PASAJEROS_AVION"]
    * 100
).round(2)

resumen_salas["TIER3_%"] = (
    resumen_salas["TIER3_ELIGIBLE_PAX"]
    / resumen_salas["TOTAL_PASAJEROS_AVION"]
    * 100
).round(2)

columnas_finales = [
    "FLIGHT_GROUP",
    "TOTAL_PASAJEROS_AVION",  # Mantenemos este para saber el total real del avión
    "TIER1_ELIGIBLE_PAX",
    "TIER1_%",
    "TIER2_ELIGIBLE_PAX",
    "TIER2_%",
    "TIER3_ELIGIBLE_PAX",
    "TIER3_%",
]

resumen_salas=resumen_salas[columnas_finales]


print("--- TOTAL DE PASAJEROS ---")
print(resumen_salas)



#Exportamos ahora a otro documento .xlsx
ruta_salida = os.path.join(
    carpeta_actual, "Resumen_salas_vip_brittish_airways.xlsx"
)

resumen_salas.to_excel(ruta_salida, index=False)

print(f"\nArchivo guardado en:\n -> {ruta_salida}")

