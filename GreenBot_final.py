
import pandas as pd
import streamlit as st
import folium
from streamlit_folium import st_folium

# Cargar base de datos
df = pd.read_excel("GreenBot_BASEDATOS.xlsx")

# Configuración general de la página
st.set_page_config(page_title="GreenBot", layout="centered")

# Colores verdes
primary_color = "#2E7D32"   # Verde oscuro
secondary_color = "#A5D6A7" # Verde claro
bg_color = "#E8F5E9"        # Fondo verde pálido

# Estilos personalizados
st.markdown(f"""
    <style>
    body {{
        background-color: {bg_color};
        color: #1B5E20;
        font-family: 'Segoe UI', sans-serif;
    }}
    .main-title {{
        text-align: center;
        font-size: 32px;
        font-weight: bold;
        color: {primary_color};
    }}
    .sub-title {{
        text-align: center;
        font-size: 18px;
        color: #33691E;
    }}
    .stButton>button {{
        background-color: {secondary_color};
        color: #1B5E20;
        border-radius: 10px;
        border: none;
        font-size: 16px;
        padding: 0.6em 1.2em;
    }}
    .stButton>button:hover {{
        background-color: {primary_color};
        color: white;
    }}
    </style>
""", unsafe_allow_html=True)

# Encabezado
st.markdown("<div class='main-title'>🌱 GreenBot</div>", unsafe_allow_html=True)
st.markdown("<div class='sub-title'>Tu asistente de reciclaje en Colina</div>", unsafe_allow_html=True)

# Filtros y búsqueda
st.markdown("### 🔍 Buscar por material o punto limpio")
busqueda = st.text_input("Escribe un material o nombre de punto limpio:")

if busqueda:
    resultados = df[df.apply(lambda row: busqueda.lower() in str(row.values).lower(), axis=1)]
else:
    resultados = df.copy()

# Mostrar resultados
st.markdown("### ♻️ Resultados encontrados")
if not resultados.empty:
    for _, row in resultados.iterrows():
        st.markdown(f"**{row.get('Nombre', 'Sin nombre')}**")
        st.markdown(f"📍 Dirección: {row.get('Dirección', 'No disponible')}")
        st.markdown(f"🕒 Horario: {row.get('Horario', 'No disponible')}")
        st.markdown(f"🧩 Materiales: {row.get('Materiales', 'No disponible')}")
        if 'Consejos' in row:
            st.markdown(f"💡 Consejo: {row['Consejos']}")
        st.markdown("---")
else:
    st.info("No se encontraron coincidencias.")

# Crear mapa
st.markdown("### 🗺️ Mapa de puntos limpios")
if 'Latitud' in df.columns and 'Longitud' in df.columns:
    mapa = folium.Map(location=[-33.3, -70.7], zoom_start=12, tiles="CartoDB positron")

    for _, row in df.iterrows():
        if pd.notna(row.get('Latitud')) and pd.notna(row.get('Longitud')):
            folium.Marker(
                [row['Latitud'], row['Longitud']],
                popup=f"<b>{row.get('Nombre', '')}</b><br>{row.get('Dirección', '')}<br>{row.get('Materiales', '')}",
                icon=folium.Icon(color='green', icon='recycle', prefix='fa')
            ).add_to(mapa)
    
    st_data = st_folium(mapa, width=700, height=500)
else:
    st.warning("La base de datos no contiene columnas 'Latitud' y 'Longitud'.")

# Chatbot simple
st.markdown("### 🤖 Chat GreenBot")
pregunta = st.text_input("Haz una pregunta sobre reciclaje:")

if pregunta:
    if "vidrio" in pregunta.lower():
        respuesta = "Puedes reciclar vidrio en el Punto Limpio Santa Elena o en Chamisero."
    elif "plástico" in pregunta.lower():
        respuesta = "Recuerda enjuagar tus envases plásticos y llevarlos al punto más cercano."
    elif "papel" in pregunta.lower() or "cartón" in pregunta.lower():
        respuesta = "El papel y cartón deben ir secos. GreenBot recomienda el punto de Piedra Roja."
    else:
        respuesta = "Gracias por tu consulta 🌿. GreenBot aún está aprendiendo, pero pronto sabrá más."
    st.success(respuesta)

st.markdown("---")
st.markdown("Desarrollado por el equipo **GreenBot**, 2025 💚")
