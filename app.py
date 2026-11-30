import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
import streamlit as st
from scipy.stats import ttest_ind

st.set_page_config(
    page_title="Calidad del Aire en Colombia | Dashboard EDA",
    layout="wide"
)

st.title("Calidad del Aire en Colombia (Promedio Anual) - Dashboard EDA")
st.write(
    "Panel interactivo basado en el Analisis Exploratorio de Datos (EDA) del conjunto "
    "Calidad del Aire en Colombia - Promedio Anual (datos.gov.co / IDEAM)."
)


@st.cache_data
def cargar_datos():
    url = "https://www.datos.gov.co/resource/kekd-7v7h.json?$limit=50000"
    try:
        df_raw = pd.read_json(url)
    except Exception:
        df_raw = pd.read_csv("dataset.csv")

    df_clean = df_raw.copy()
    for col in ["promedio", "mediana", "m_ximo", "a_o"]:
        if col in df_clean.columns:
            df_clean[col] = pd.to_numeric(df_clean[col], errors="coerce")

    for col in ["variable", "nombre_del_departamento", "nombre_del_municipio", "estaci_n"]:
        if col in df_clean.columns:
            df_clean[col] = df_clean[col].astype(str).str.strip()
            df_clean.loc[df_clean[col].isin(["nan", "None", ""]), col] = None

    return df_clean


df = cargar_datos()

# ---------------------------------------------------------
# SIDEBAR - FILTROS INTERACTIVOS
# ---------------------------------------------------------
with st.sidebar:
    st.header("Filtros interactivos")

    contaminantes = sorted(df["variable"].dropna().unique())
    indice_pm10 = contaminantes.index("PM10") if "PM10" in contaminantes else 0
    contaminante_sel = st.selectbox(
        "Selecciona el contaminante o variable:",
        contaminantes,
        index=indice_pm10
    )

    departamentos = ["Todos"] + sorted(df["nombre_del_departamento"].dropna().unique())
    depto_sel = st.selectbox(
        "Selecciona el departamento:",
        departamentos
    )

    anio_min = int(df["a_o"].min())
    anio_max = int(df["a_o"].max())
    rango_anios = st.slider(
        "Selecciona el rango de años:",
        min_value=anio_min,
        max_value=anio_max,
        value=(anio_min, anio_max)
    )

df_filtrado = df[df["variable"] == contaminante_sel].copy()
if depto_sel != "Todos":
    df_filtrado = df_filtrado[df_filtrado["nombre_del_departamento"] == depto_sel]
df_filtrado = df_filtrado[
    (df_filtrado["a_o"] >= rango_anios[0]) & (df_filtrado["a_o"] <= rango_anios[1])
]

# ---------------------------------------------------------
# SECCIÓN 1: EXPLORACIÓN DE DATOS
# ---------------------------------------------------------
st.header("1. Exploración de datos")

conteo = len(df_filtrado)
media_val = df_filtrado["promedio"].mean()
std_val = df_filtrado["promedio"].std()

col1, col2, col3 = st.columns(3)
col1.metric("Conteo de registros", f"{conteo:,}")
col2.metric("Media del promedio", f"{media_val:.2f}" if pd.notna(media_val) else "Sin datos")
col3.metric("Desviación estándar", f"{std_val:.2f}" if pd.notna(std_val) else "Sin datos")

columnas_mostrar = [
    "a_o", "nombre_del_departamento", "nombre_del_municipio",
    "estaci_n", "variable", "unidades", "promedio", "mediana", "m_ximo"
]
columnas_existentes = [c for c in columnas_mostrar if c in df_filtrado.columns]
st.dataframe(df_filtrado[columnas_existentes], use_container_width=True, height=300)

# ---------------------------------------------------------
# SECCIÓN 2: VISUALIZACIONES (TAREA 3 - PARTE 3)
# ---------------------------------------------------------
st.header("2. Visualizaciones")

graf_col1, graf_col2 = st.columns(2)

# Gráfico 1: Barras de frecuencia por variable/contaminante (actualizado por depto y años)
with graf_col1:
    st.subheader("Frecuencia de registros por variable")
    df_freq = df[(df["a_o"] >= rango_anios[0]) & (df["a_o"] <= rango_anios[1])]
    if depto_sel != "Todos":
        df_freq = df_freq[df_freq["nombre_del_departamento"] == depto_sel]

    frecuencias = df_freq["variable"].value_counts().head(10)
    fig1, ax1 = plt.subplots(figsize=(8, 4))
    if not frecuencias.empty:
        sns.barplot(x=frecuencias.index, y=frecuencias.values, ax=ax1)
        ax1.set_title("Top 10 variables más registradas")
        ax1.set_xlabel("Variable / Contaminante")
        ax1.set_ylabel("Número de registros")
        plt.xticks(rotation=45, ha="right")
    else:
        ax1.text(0.5, 0.5, "Sin registros para los filtros seleccionados", ha="center", va="center")
    plt.tight_layout()
    st.pyplot(fig1)

# Gráfico 2: Tendencia anual del promedio (actualizado por contaminante, depto y años)
with graf_col2:
    st.subheader("Tendencia anual del promedio")
    tendencia = (
        df_filtrado.dropna(subset=["a_o", "promedio"])
        .groupby("a_o")["promedio"]
        .mean()
        .reset_index()
        .sort_values("a_o")
    )
    fig2, ax2 = plt.subplots(figsize=(8, 4))
    if not tendencia.empty:
        sns.lineplot(data=tendencia, x="a_o", y="promedio", marker="o", ax=ax2)
        ax2.set_title(f"Evolución anual de {contaminante_sel}")
        ax2.set_xlabel("Año")
        ax2.set_ylabel("Concentración promedio")
        ax2.grid(True, alpha=0.3)
    else:
        ax2.text(0.5, 0.5, "Sin datos anuales para los filtros seleccionados", ha="center", va="center")
    plt.tight_layout()
    st.pyplot(fig2)

# Gráfico 3: Dispersión promedio vs. mediana (actualizado por filtros)
st.subheader("Relación entre promedio y mediana")
df_disp = df_filtrado.dropna(subset=["promedio", "mediana"])
fig3, ax3 = plt.subplots(figsize=(9, 4))
if not df_disp.empty:
    sns.scatterplot(data=df_disp, x="promedio", y="mediana", alpha=0.6, ax=ax3)
    ax3.set_title(f"Promedio vs. Mediana ({contaminante_sel})")
    ax3.set_xlabel("Promedio de concentración")
    ax3.set_ylabel("Mediana de concentración")
    ax3.grid(True, alpha=0.3)
else:
    ax3.text(0.5, 0.5, "Sin datos de promedio y mediana para este filtro", ha="center", va="center")
plt.tight_layout()
st.pyplot(fig3)

# ---------------------------------------------------------
# SECCIÓN 3: VALIDACIÓN ESTADÍSTICA (TAREA 3 - PARTE 1)
# ---------------------------------------------------------
st.header("3. Validación estadística")

pm10 = df[df["variable"] == "PM10"]["promedio"].dropna()
pm25 = df[df["variable"] == "PM2.5"]["promedio"].dropna()

if len(pm10) > 1 and len(pm25) > 1:
    resultado = ttest_ind(pm10, pm25, equal_var=False)

    c1, c2, c3 = st.columns(3)
    c1.metric("Promedio general PM10", f"{pm10.mean():.2f}")
    c2.metric("Promedio general PM2.5", f"{pm25.mean():.2f}")
    c3.metric("Valor p (prueba de comparación)", f"{resultado.pvalue:.4e}")

    if resultado.pvalue < 0.05:
        st.info(
            "Los niveles promedio de PM10 y PM2.5 en el conjunto de datos "
            "muestran una diferencia real y consistente, no atribuible al azar. En términos prácticos, "
            "ambos tipos de partículas tienen comportamientos distintos y deben revisarse por separado "
            "al evaluar la calidad del aire o definir controles."
        )
    else:
        st.info(
            "Con la información disponible, no se evidencia una "
            "diferencia clara entre los promedios de PM10 y PM2.5."
        )
else:
    st.warning("No hay suficientes datos de PM10 y PM2.5 para realizar la prueba estadística.")

# ---------------------------------------------------------
# SECCIÓN 4: HALLAZGOS / NARRATIVA PARA AUDIENCIA NO TÉCNICA
# ---------------------------------------------------------
st.header("4. Hallazgos y lectura para toma de decisiones")

st.markdown("""
### ¿Qué analicé?
Revisé el conjunto de datos **Calidad del Aire en Colombia – Promedio Anual**, publicado en el portal de datos abiertos del país a partir de información ambiental asociada al IDEAM. Este archivo reúne más de 30.600 registros anuales provenientes de estaciones de monitoreo ubicadas en distintos departamentos y municipios, donde se miden partículas suspendidas en el aire, gases y condiciones del clima como viento, lluvia, temperatura y humedad.

### ¿Qué encontré?
Encontré que las partículas finas **PM10** y **PM2.5** son las que más se registran en el país y concentran cerca de un tercio de todas las mediciones. Al observar el comportamiento del **PM10** entre 2011 y 2025, se aprecia una reducción general en su promedio anual, pasando de 42,66 en 2011 a 26,65 en 2025. También noté que el promedio y el valor central suelen subir o bajar juntos, que cuando crecen los excesos frente a los límites establecidos también aumentan los días con esos excesos, y que las estaciones se concentran principalmente en zonas urbanas e industriales.

### ¿Qué significa?
Esto significa que existe información útil para seguir la contaminación del aire en las principales ciudades y corredores productivos, pero una baja en el promedio general no asegura que todos los municipios o sectores tengan aire limpio. Además, unos pocos registros muy altos pueden empujar el promedio hacia arriba y la cobertura desigual entre regiones impide asumir que todo el país presenta las mismas condiciones.

### ¿Qué se recomendaría?
- **Evaluar cada contaminante y cada territorio por separado:** evitar mezclar variables con distintas escalas o sacar conclusiones locales a partir de un promedio nacional.
- **Revisar los picos altos antes de tomar decisiones:** verificar si los valores elevados responden a actividad industrial, tráfico o condiciones locales, o si requieren revisión de la medición.
- **Fortalecer la cobertura de monitoreo en zonas con pocos datos:** ampliar el seguimiento en regiones menos representadas para apoyar decisiones ambientales más equilibradas.
""")

st.subheader("Visualizaciones clave para la narrativa")
n_col1, n_col2 = st.columns(2)

with n_col1:
    pm10_anual = (
        df[df["variable"] == "PM10"]
        .dropna(subset=["a_o", "promedio"])
        .groupby("a_o")["promedio"]
        .mean()
        .reset_index()
        .sort_values("a_o")
    )
    fig_n1, ax_n1 = plt.subplots(figsize=(7, 4))
    sns.lineplot(data=pm10_anual, x="a_o", y="promedio", marker="o", ax=ax_n1)
    ax_n1.set_title("Evolución del promedio anual de PM10 (2011–2025)")
    ax_n1.set_xlabel("Año de registro")
    ax_n1.set_ylabel("Nivel promedio anual")
    ax_n1.grid(True, alpha=0.3)
    plt.tight_layout()
    st.pyplot(fig_n1)

with n_col2:
    top_deptos = (
        df[df["variable"] == "PM10"]
        .dropna(subset=["nombre_del_departamento", "promedio"])
        .groupby("nombre_del_departamento")["promedio"]
        .mean()
        .sort_values(ascending=False)
        .head(5)
    )
    fig_n2, ax_n2 = plt.subplots(figsize=(7, 4))
    sns.barplot(x=top_deptos.values, y=top_deptos.index, ax=ax_n2)
    ax_n2.set_title("Departamentos con mayor promedio registrado de PM10")
    ax_n2.set_xlabel("Nivel promedio registrado")
    ax_n2.set_ylabel("Departamento")
    plt.tight_layout()
    st.pyplot(fig_n2)