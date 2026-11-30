# Dashboard Interactivo: Calidad del Aire en Colombia (Promedio Anual)

## Descripcion del proyecto
Este proyecto transforma el Analisis Exploratorio de Datos (EDA) desarrollado sobre el conjunto **Calidad del Aire en Colombia - Promedio Anual** (disponible en el portal de datos abiertos de Colombia e informacion asociada al IDEAM) en un dashboard interactivo creado con **Streamlit**. El objetivo es comunicar los resultados del estudio a directivos, tomadores de decisiones y publico no tecnico de forma clara y visual.

La aplicacion permite filtrar los registros por contaminante, departamento y rango de anos, actualizando automaticamente las metricas principales, la tabla de datos y las visualizaciones. Ademas, incluye el resultado de la prueba estadistica comparativa entre PM10 y PM2.5 explicado en lenguaje cotidiano y una narrativa ejecutiva con recomendaciones practicas.

Se eligio este dataset porque permite evaluar patrones temporales y territoriales de la contaminacion atmosferica en Colombia, apoyando la gestion ambiental y la salud publica con datos reales.

## Captura de pantalla
*(Reemplazar esta linea con la captura de pantalla del dashboard funcionando una vez publicado)*
![Captura del Dashboard](captura_dashboard.png)

## Enlace al dashboard publicado
- **Streamlit Community Cloud:** [Enlace pendiente de despliegue](https://share.streamlit.io/)

## Hallazgos principales del EDA
1. **Predominio de PM10 y PM2.5:** Las particulas suspendidas PM10 y PM2.5 concentran la mayor cantidad de mediciones dentro del sistema de monitoreo nacional.
2. **Tendencia descendente del PM10:** Entre 2011 y 2025 el promedio anual de PM10 disminuyo de 42,66 a 26,65, aunque este comportamiento general no refleja de manera uniforme a todos los municipios.
3. **Relacion entre promedio, mediana y excedencias:** Existe una asociacion muy fuerte entre el promedio y la mediana (r = 0,980), asi como entre el numero de excedencias y los dias de excedencia (r = 0,846).
4. **Concentracion geografica y valores extremos:** La mayor parte de las estaciones se ubica en centros urbanos e industriales, y existen valores altos aislados que requieren revision por contaminante.

## Instrucciones de instalacion y ejecucion local

1. **Clonar el repositorio:**
   ```bash
   git clone https://github.com/TU-USUARIO/TU-REPOSITORIO.git
   cd TU-REPOSITORIO
   ```

2. **Crear y activar un entorno virtual (opcional pero recomendado):**
   ```bash
   python -m venv venv
   # En Windows:
   venv\Scripts\activate
   # En Linux/macOS:
   source venv/bin/activate
   ```

3. **Instalar las librerias requeridas:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Ejecutar la aplicacion Streamlit:**
   ```bash
   streamlit run app.py
   ```

## Datos academicos
- **Estudiante:** Raul Fernando Medina Sandoval (Codigo: 74377739)
- **Grupo:** 203008069_20
- **Curso:** Programacion para el Analisis de Datos
- **Universidad:** Universidad Nacional Abierta y a Distancia (UNAD)
- **Fecha:** Noviembre de 2026