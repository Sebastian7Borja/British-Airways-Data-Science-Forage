import os
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

carpeta_actual=r"C:\Users\USUARIO\Desktop\FORAGE\Data Science - British Airways\Tarea 2"

ruta_archivo = os.path.join(carpeta_actual, "customer_booking.csv")

df=pd.read_csv(ruta_archivo, encoding="ISO-8859-1")

y=df["booking_complete"]
X_raw=df.drop("booking_complete", axis=1)

print("--- VISTA PREVIA DE LAS PISTAS (X_raw) ---")
print(X_raw.head(3))

X = pd.get_dummies(X_raw, drop_first=True) #Cambiamos el texto de movil e internet a números

print("--- COMPARACIÓN DE COLUMNAS ---")
print(f"Columnas antes de convertir (texto incluido): {X_raw.shape[1]}")
print(f"Columnas después de convertir (puros números): {X.shape[1]}")

print("\n--- VISTA PREVIA DE LAS PISTAS NUMÉRICAS (X) ---")
print(X.head(3))

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.20, random_state=42
)

print("--- DIVISIÓN DE LOS DATOS ---")
print(
    f"Grupo de ENTRENAMIENTO (para estudiar): {len(X_train)} clientes"
    f" ({len(X_train)/len(X)*100:.0f}%)"
)
print(
    f"Grupo de PRUEBA (examen final):         {len(X_test)} clientes"
    f" ({len(X_test)/len(X)*100:.0f}%)"
)

print(
    f"\nVerificación -> Pistas de prueba: {X_test.shape[0]} | Respuestas de"
    f" prueba: {len(y_test)}"
)

print(
    "\nEntrenando el modelo Random Forest con 50,000 datos (es mi primera vez estoy emocionado)..."
)

modelo_bosque = RandomForestClassifier(
    n_estimators=100, random_state=42, n_jobs=-1
)

modelo_bosque.fit(X_train, y_train)

print("¡Ya quedó!")

print("\nTomando el examen final con los 10,000 clientes de prueba...")

predicciones = modelo_bosque.predict(X_test) #X_test son las preguntas que habían quedado separadas para evaluar

exactitud = accuracy_score(y_test, predicciones)

print(f" Exactitud General del Modelo (Accuracy): {exactitud * 100:.2f}%")

#Hallando qué variable influyó en la decisión de comprar o no comprar
importancias = pd.DataFrame(
    {"Variable": X.columns, "Importancia": modelo_bosque.feature_importances_}
)

top_10 = importancias.sort_values(by="Importancia", ascending=False).head(10)
top_10["Importancia (%)"] = (top_10["Importancia"] * 100).round(2)
print("\nLas variables más relevantes para la toma de decisiones fueron:\n")
print(top_10[["Variable", "Importancia (%)"]].to_string(index=False))
