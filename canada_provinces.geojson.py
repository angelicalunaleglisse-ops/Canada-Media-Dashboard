"""
📊 Canadá Media Dashboard - Versión Profesional
Dashboard interactivo para analizar el consumo de medios en Canadá según variables demográficas.
Incluye:
- Consumo por tipo de medio (TV, Radio, Digital, Redes Sociales)
- Segmentación por edad
- Mapas geográficos interactivos por provincia usando shapefile GeoJSON
"""

import pandas as pd
import streamlit as st
import plotly.express as px
import geopandas as gpd

# -----------------------------------
# 🔹 Datos simulados de consumo por provincia y demografía
# -----------------------------------
data = [
    {"province": "Ontario", "age_group": "18-34", "TV": 3, "Radio": 2, "Digital": 5, "SocialMedia": 6},
    {"province": "Ontario", "age_group": "35-54", "TV": 5, "Radio": 3, "Digital": 4, "SocialMedia": 3},
    {"province": "Quebec", "age_group": "18-34", "TV": 2, "Radio": 2, "Digital": 6, "SocialMedia": 5},
    {"province": "Quebec", "age_group": "35-54", "TV": 4, "Radio": 3, "Digital": 4, "SocialMedia": 3},
    {"province": "British Columbia", "age_group": "18-34", "TV": 2, "Radio": 1, "Digital": 5, "SocialMedia": 6},
    {"province": "British Columbia", "age_group": "35-54", "TV": 4, "Radio": 2, "Digital": 4, "SocialMedia": 3},
    {"province": "Alberta", "age_group": "18-34", "TV": 3, "Radio": 2, "Digital": 5, "SocialMedia": 5},
    {"province": "Alberta", "age_group": "35-54", "TV": 5, "Radio": 3, "Digital": 4, "SocialMedia": 3},
]
df = pd.DataFrame(data)

# -----------------------------------
# 🔹 Convertir columnas de medios a numérico
# -----------------------------------
media_columns = ["TV", "Radio", "Digital", "SocialMedia"]
df[media_columns] = df[media_columns].apply(pd.to_numeric, errors='coerce')

# -----------------------------------
# 🌐 Configuración de Streamlit
# -----------------------------------
st.set_page_config(page_title="Canadá Media Dashboard", layout="wide")
st.title("📊 Consumo de Medios en Canadá - Profesional")

# -----------------------------------
# 🔹 Filtros interactivos
# -----------------------------------
province_options = df["province"].unique()
selected_province = st.selectbox("Selecciona una provincia", province_options)

age_options = df["age_group"].unique()
selected_age = st.selectbox("Selecciona grupo de edad", age_options)

filtered_df = df[(df["province"] == selected_province) & (df["age_group"] == selected_age)]
st.subheader(f"Consumo de medios en {selected_province}, edad {selected_age}")
st.write(filtered_df)

# -----------------------------------
# 🔹 Gráfico de barras consumo por tipo de medio
# -----------------------------------
fig_bar = px.bar(
    filtered_df.melt(id_vars=["province", "age_group"], value_vars=media_columns, 
                     var_name="Media", value_name="Hours_per_week"),
    x="Media",
    y="Hours_per_week",
    color="Media",
    title=f"Consumo de medios por tipo - {selected_province} ({selected_age})",
    text="Hours_per_week"
)
st.plotly_chart(fig_bar, use_container_width=True)

# -----------------------------------
# 🔹 Mapa interactivo por provincia
# -----------------------------------
st.header("🗺 Consumo Digital promedio por provincia")

# Cargar GeoJSON de provincias de Canadá
# Descarga ejemplo: https://github.com/codeforamerica/click_that_hood/blob/master/public/data/canada.geojson
geojson_path = "canada_provinces.geojson"
gdf = gpd.read_file(geojson_path)

# Agrupar consumo digital por provincia
map_df = df.groupby("province", as_index=False)[["Digital"]].mean()

# Unir GeoDataFrame con consumo digital
gdf = gdf.merge(map_df, left_on="name", right_on="province")

# Crear mapa interactivo con Plotly
fig_map = px.choropleth_mapbox(
    gdf,
    geojson=gdf.geometry,
    locations=gdf.index,
    color="Digital",
    mapbox_style="carto-positron",
    center={"lat": 56, "lon": -96},
    zoom=3,
    opacity=0.6,
    hover_name="province",
    title="Horas promedio de consumo Digital por provincia"
)
st.plotly_chart(fig_map, use_container_width=True)

# -----------------------------------
# Notas y fuentes
# -----------------------------------
st.markdown("""
### 📌 Notas
- Datos simulados para propósitos de análisis y visualización.
- Columnas: TV, Radio, Digital, SocialMedia representan horas promedio semanales.
- Para versión real, reemplazar con datos de Statistics Canada u encuestas privadas.
- Mapa interactivo usando shapefile GeoJSON de provincias de Canadá.
""")