# Dashboard Interactivo: Calidad del Aire en Colombia (Promedio Anual)

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://dashboard-calidad-aire-colombia-rfmedinas.streamlit.app/)

## Descripción del proyecto

Este proyecto transforma el Análisis Exploratorio de Datos (EDA) desarrollado sobre el conjunto **Calidad del Aire en Colombia – Promedio Anual** (disponible en el portal de datos abiertos de Colombia e información asociada al IDEAM) en un dashboard interactivo creado con **Streamlit**. El objetivo es comunicar los resultados del estudio a directivos, tomadores de decisiones y público no técnico de forma clara, accesible y visual.

La aplicación permite filtrar los registros por contaminante o variable ambiental, departamento y rango de años, actualizando automáticamente las métricas principales, la tabla de datos y las visualizaciones. Además, presenta el resultado de la prueba estadística comparativa entre **PM10** y **PM2.5** explicado en lenguaje cotidiano y una narrativa ejecutiva orientada a la acción.

Se eligió este conjunto de datos por su relevancia ambiental y de salud pública en Colombia, permitiendo identificar variaciones territoriales y tendencias históricas que apoyan la gestión ambiental.

## Captura de pantalla

![Captura del Dashboard](captura_dashboard.png)

## Enlace al dashboard publicado

* **Streamlit Community Cloud:** [https://dashboard-calidad-aire-colombia-rfmedinas.streamlit.app/](https://dashboard-calidad-aire-colombia-rfmedinas.streamlit.app/)

## Hallazgos principales del EDA

1. **Prioridad en el monitoreo de partículas finas (PM10 y PM2.5):** Las partículas suspendidas PM10 y PM2.5 concentran cerca de un tercio de todas las mediciones registradas en el país, consolidándose como el eje principal de vigilancia de la calidad del aire frente a otros contaminantes y variables climáticas.

2. **Tendencia general descendente en PM10 (2011–2025):** El promedio anual de PM10 pasó de 42,66 en 2011 a 26,65 en 2025 (una reducción cercana al 37,5 %). No obstante, esta caída en el promedio global no garantiza que todos los municipios hayan mejorado por igual, debido a diferencias en la cobertura de las estaciones a lo largo del tiempo.

3. **Diferencia comprobada entre PM10 y PM2.5:** La validación estadística confirma que los niveles promedio de PM10 y PM2.5 se comportan de manera distinta y no por casualidad, por lo que cada contaminante debe evaluarse por separado al definir metas o alertas ambientales.

4. **Coincidencia entre valores centrales y días de excedencia:** El promedio y el valor central (mediana) de las mediciones tienden a moverse de forma muy cercana; asimismo, cuando aumentan los excesos frente a los límites permitidos, también crecen los días con mala calidad del aire.

5. **Concentración urbana e influencia de valores extremos:** La mayor parte de las estaciones se ubica en centros urbanos e industriales (como Bogotá D.C., Antioquia, Valle del Cauca, Cundinamarca y Cesar), y existen episodios aislados con valores muy altos que elevan los promedios y requieren revisión antes de tomar decisiones.

## Instrucciones de instalación y ejecución local

1. **Clonar el repositorio:**

   ```bash
   git clone https://github.com/rfmedinas/dashboard-calidad-aire-colombia.git
   cd dashboard-calidad-aire-colombia
   ```

2. **Crear y activar un entorno virtual (opcional pero recomendado):**

   ```bash
   python -m venv venv
   # En Windows:
   venv\Scripts\activate
   # En Linux/macOS:
   source venv/bin/activate
   ```

3. **Instalar las librerías requeridas:**

   ```bash
   pip install -r requirements.txt
   ```

4. **Ejecutar la aplicación Streamlit:**

   ```bash
   streamlit run app.py
   ```

## Datos académicos

* **Estudiante:** Raul Fernando Medina Sandoval (Código: 74377739)
* **Grupo:** 203008069_20
* **Curso:** Programación para el Análisis de Datos
* **Universidad:** Universidad Nacional Abierta y a Distancia (UNAD)
* **Fecha:** Noviembre de 2026