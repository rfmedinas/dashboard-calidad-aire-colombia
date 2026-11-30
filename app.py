import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import ttest_ind

st.set_page_config(page_title="Dashboard Calidad del Aire - Colombia", layout="wide")

st.title("Calidad del Aire en Colombia (Promedio Anual) - Dashboard EDA")
st.write("Analisis exploratorio interactivo basado en los registros del portal de datos abiertos de Colombia (IDEAM).")


@st.cache_data
def cargar_datos():
    url = "https://www.datos.gov.co/resource/kekd-7v7h.json?$limit=50000"
    try:
        df = pd.read_json(url)
    except Exception:
        df = pd.read_csv("dataset.csv")
    return df


df = cargar_datos()

df["promedio"] = pd.to_numeric(df["promedio"], errors="coerce")
df["mediana"] = pd.to_numeric(df["mediana"], errors="coerce")
df["a_o"] = pd.to_numeric(df["a_o"], errors="coerce")

with st.sidebar:
    st.header("Filtros")

    contaminantes = sorted(df["variable"].dropna().unique())
    indice_pm10 = contaminantes.index("PM10") if "PM10" in contaminantes else 0
    contaminante_sel = st.selectbox("Selecciona el contaminante:", contaminantes, index=indice_pm10)

    departamentos = ["Todos"] + sorted(df["nombre_del_departamento"].dropna().unique())
    depto_sel = st.selectbox("Selecciona el departamento:", departamentos)

    anio_min = int(df["a_o"].min())
    anio_max = int(df["a_o"].max())
    rango_anios = st.slider("Selecciona el rango de anos:", anio_min, anio_max, (anio_min, anio_max))

df_filtrado = df[df["variable"] == contaminante_sel]
if depto_sel != "Todos":
    df_filtrado = df_filtrado[df_filtrado["nombre_del_departamento"] == depto_sel]
df_filtrado = df_filtrado[(df_filtrado["a_o"] >= rango_anios[0]) & (df_filtrado["a_o"] <= rango_anios[1])]

st.header("1. Exploracion de datos")

col1, col2, col3 = st.columns(3)
col1.metric("Cantidad de registros", len(df_filtrado))
col2.metric("Media del promedio", f"{df_filtrado['promedio'].mean():.2f}" if len(df_filtrado) > 0 else "0.00")
col3.metric("Desviacion estandar", f"{df_filtrado['promedio'].std():.2f}" if len(df_filtrado) > 1 else "0.00")

columnas_mostrar = [
    "a_o", "nombre_del_departamento", "nombre_del_municipio",
    "estaci_n", "variable", "unidades", "promedio", "mediana", "m_ximo"
]
columnas_existentes = [c for c in columnas_mostrar if c in df_filtrado.columns]
st.dataframe(df_filtrado[columnas_existentes], use_container_width=True)

st.header("2. Visualizaciones")

graf_col1, graf_col2 = st.columns(2)

with graf_col1:
    st.subheader("Contaminantes mas frecuentes")
    df_temp = df[(df["a_o"] >= rango_anios[0]) & (df["a_o"] <= rango_anios[1])]
    if depto_sel != "Todos":
        df_temp = df_temp[df_temp["nombre_del_departamento"] == depto_sel]

    frecuencias = df_temp["variable"].value_counts().head(10)
    fig1, ax1 = plt.subplots(figsize=(8, 4))
    sns.barplot(x=frecuencias.index, y=frecuencias.values, ax=ax1)
    ax1.set_title("Top 10 variables mas registradas")
    ax1.set_xlabel("Contaminante / Variable")
    ax1.set_ylabel("Numero de registros")
    plt.xticks(rotation=45)
    plt.tight_layout()
    st.pyplot(fig1)

with graf_col2:
    st.subheader("Tendencia anual del promedio")
    tendencia = df_filtrado.groupby("a_o")["promedio"].mean().reset_index()
    fig2, ax2 = plt.subplots(figsize=(8, 4))
    sns.lineplot(data=tendencia, x="a_o", y="promedio", marker="o", ax=ax2)
    ax2.set_title(f"Evolucion anual promedio de {contaminante_sel}")
    ax2.set_xlabel("Ano")
    ax2.set_ylabel("Concentracion promedio")
    ax2.grid(True)
    plt.tight_layout()
    st.pyplot(fig2)

st.subheader("Relacion entre promedio y mediana")
fig3, ax3 = plt.subplots(figsize=(9, 4))
sns.scatterplot(data=df_filtrado, x="promedio", y="mediana", ax=ax3)
ax3.set_title(f"Promedio vs. Mediana ({contaminante_sel})")
ax3.set_xlabel("Promedio de concentracion")
ax3.set_ylabel("Mediana de concentracion")
plt.tight_layout()
st.pyplot(fig3)

st.header("3. Validacion estadistica")

pm10 = df[df["variable"] == "PM10"]["promedio"].dropna()
pm25 = df[df["variable"] == "PM2.5"]["promedio"].dropna()

resultado = ttest_ind(pm10, pm25, equal_var=False)

c1, c2, c3 = st.columns(3)
c1.metric("Media PM10", f"{pm10.mean():.2f}")
c2.metric("Media PM2.5", f"{pm25.mean():.2f}")
c3.metric("Valor p", f"{resultado.pvalue:.4e}")

if resultado.pvalue < 0.05:
    st.info(
        "Interpretacion en lenguaje claro: Existe una diferencia real y comprobada entre los niveles "
        "promedio de PM10 y PM2.5 en Colombia. Esta diferencia no ocurre por casualidad, lo que indica "
        "que ambos contaminantes tienen comportamientos distintos y deben evaluarse por separado."
    )
else:
    st.info(
        "Interpretacion en lenguaje claro: No se encontro evidencia suficiente para afirmar que exista "
        "una diferencia real entre los promedios de PM10 y PM2.5."
    )

st.header("4. Hallazgos y conclusiones para toma de decisiones")

st.markdown("""
### Que analice?
Analice el conjunto de datos **Calidad del Aire en Colombia - Promedio Anual**, publicado en el portal de datos abiertos del pais con informacion asociada al IDEAM. Este archivo reune mas de 30.600 registros anuales tomados en estaciones de monitoreo de distintos departamentos y municipios, incluyendo contaminantes como particulas en el aire, gases y variables del clima como viento, lluvia, temperatura y humedad.

### Que encontre?
Encontre que las particulas finas **PM10** y **PM2.5** son las mas medidas en Colombia y concentran cerca de un tercio de todos los registros. Al revisar el comportamiento de PM10 entre 2011 y 2025, se observa una disminucion general en el promedio anual, pasando de 42,66 en 2011 a 26,65 en 2025. Tambien identifique que los valores promedio y los valores centrales suelen moverse de forma muy parecida, que cuando aumentan los excesos frente a los limites permitidos tambien aumentan los dias con mala calidad del aire, y que las estaciones se concentran sobre todo en centros urbanos e industriales.

### Que significa?
Esto significa que el pais cuenta con informacion valiosa para vigilar la contaminacion en sus principales ciudades y zonas industriales, pero una mejora en el promedio nacional no garantiza que todos los municipios tengan aire mas limpio. Ademas, unos pocos episodios extremos pueden elevar bastante los promedios y la baja cobertura en varias regiones impide asumir que todo el pais se comporta igual.

### Que se recomendaria?
- **Analizar cada contaminante y cada region por separado**, sin mezclar medidas distintas ni sacar conclusiones locales a partir de promedios nacionales.
- **Revisar los valores muy altos antes de tomar decisiones**, diferenciando entre eventos reales de contaminacion industrial o vehicular y posibles fallas en los equipos.
- **Ampliar la red de monitoreo en zonas con pocos registros**, para lograr una vigilancia ambiental mas equilibrada en todo el territorio nacional.
""")

st.subheader("Graficos clave de resumen")
n_col1, n_col2 = st.columns(2)

with n_col1:
    pm10_anual = df[df["variable"] == "PM10"].groupby("a_o")["promedio"].mean().reset_index()
    fig_n1, ax_n1 = plt.subplots(figsize=(7, 4))
    sns.lineplot(data=pm10_anual, x="a_o", y="promedio", marker="o", ax=ax_n1)
    ax_n1.set_title("Comportamiento anual de particulas PM10 (2011 - 2025)")
    ax_n1.set_xlabel("Ano")
    ax_n1.set_ylabel("Nivel promedio anual")
    ax_n1.grid(True)
    plt.tight_layout()
    st.pyplot(fig_n1)

with n_col2:
    top_deptos = (
        df[df["variable"] == "PM10"]
        .groupby("nombre_del_departamento")["promedio"]
        .mean()
        .sort_values(ascending=False)
        .head(5)
    )
    fig_n2, ax_n2 = plt.subplots(figsize=(7, 4))
    sns.barplot(x=top_deptos.values, y=top_deptos.index, ax=ax_n2)
    ax_n2.set_title("Departamentos con mayor nivel promedio de PM10")
    ax_n2.set_xlabel("Nivel promedio registrado")
    ax_n2.set_ylabel("Departamento")
    plt.tight_layout()
    st.pyplot(fig_n2)