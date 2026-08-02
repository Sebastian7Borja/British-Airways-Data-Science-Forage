# ✈️ British Airways - Data Science Virtual Experience Program (Forage)

Este repositorio contiene la resolución integral de los retos de analítica de datos y aprendizaje automático del **Programa de Experiencia Virtual en Ciencia de Datos de British Airways** (a través de la plataforma Forage).

---

## 📌 Contenido del Proyecto

### 🔹 Tarea 1: Gestión y Análisis de Capacidad en Salas VIP (*Lounge Capacity Analysis*)
* **Objetivo:** Analizar la programación de vuelos para evaluar la presión y congestión de pasajeros con estatus de lealtad en las salas VIP del aeropuerto.
* **Metodología y Herramientas:**
  * Uso de **Python (Pandas)** para segmentar vuelos en una matriz 2x2: *Long-haul vs. Short-haul* y *Peak vs. Off-Peak* (horas pico de 06:00 a 10:59 AM).
  * Evaluación programática de la elegibilidad de pasajeros (**Tier 1, Tier 2 y Tier 3**) contra la capacidad total del avión (*First, Business y Economy*).
* **Hallazgo Clave:** La fidelidad del usuario frecuentemente desafía la distancia del vuelo; se identificó una participación de hasta **16.8% de pasajeros Tier 3 en vuelos cortos (*Short-haul*)**, evidenciando la necesidad de optimizar la capacidad en rutas europeas.

---

### 🔹 Tarea 2: Modelado Predictivo de Reservas (*Customer Booking Prediction*)
* **Objetivo:** Transformar una estrategia de adquisición de clientes *reactiva* en una **proactiva**, anticipando si un cliente que cotiza en la web completará su reserva (`booking_complete`).
* **Metodología y Herramientas:**
  * **Preprocesamiento:** Transformación de variables categóricas (*One-Hot Encoding*), expandiendo el dataset de 13 columnas originales a **918 variables numéricas** debido a la alta cardinalidad de rutas y países.
  * **Algoritmo de Machine Learning:** Implementación de un **Random Forest Classifier** (`scikit-learn`) con un ensamble de 100 árboles de decisión y una división estratégica 80% entrenamiento / 20% prueba (`train_test_split`).
* **Rendimiento y Resultados:**
  * Exactitud del modelo (**Accuracy**): **85.00%** sobre datos no vistos.
  * **Top 3 Variables Clave (*Feature Importance*):**
    1. **`purchase_lead` (14.99%):** Días de anticipación entre búsqueda y vuelo.
    2. **`flight_hour` (12.31%):** Conveniencia en la hora de salida del vuelo.
    3. **`length_of_stay` (11.27%):** Duración del viaje (separa turistas de navegantes casuales).

---

## 🛠️ Tecnologías Utilizadas
* **Lenguaje:** Python 3
* **Librerías de Análisis:** `pandas`, `numpy`
* **Machine Learning:** `scikit-learn` (`RandomForestClassifier`, `train_test_split`, `accuracy_score`)

---

## 📄 Certificación y Entregables
* Presentación ejecutiva de 1 diapositiva diseñada para la toma de decisiones gerenciales.
* Código documentado paso a paso con justificaciones del modelo.
