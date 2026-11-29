
import streamlit as st
import pandas as pd
import joblib

# ==========================================
# CONFIGURACION GENERAL
# ==========================================

st.set_page_config(
    page_title="ArvejaAI",
    page_icon="🌱",
    layout="wide"
)

# ==========================================
# CARGAR MODELO
# ==========================================

@st.cache_resource
def cargar_modelo():
    with open("ArvejaAI_modelo_rendimiento.pkl", "rb") as archivo:
        return pickle.load(archivo)

try:
    modelo = cargar_modelo()
except Exception as error:
    st.error("Error al cargar el modelo:")
    st.exception(error)
    st.stop()

# ==========================================
# VARIABLES DEL MODELO
# ==========================================

municipios = ["Ipiales", "Pupiales"]

veredas = [
    "Chaguaipe",
    "Espino Sur",
    "Imbula Grande",
    "José María Hernández",
    "La Victoria",
    "Las Lajas",
    "Miraflores",
    "San Juan",
    "Santa Lucía",
    "Yaramal"
]

temporadas = ["Intermedia", "Primera", "Segunda"]

variedades = [
    "Alcalá",
    "Andina",
    "ICA-Tominé",
    "Obonuco Andina",
    "San Isidro",
    "Santa Isabel"
]

tipos_suelo = [
    "Arcilloso",
    "Franco",
    "Franco arcilloso",
    "Franco arenoso",
    "Orgánico"
]

# ==========================================
# ENCABEZADO
# ==========================================

st.title("🌱 ArvejaAI")
st.subheader("Sistema inteligente de predicción del rendimiento de arveja")

st.write(
    "Herramienta basada en Machine Learning para estimar "
    "el rendimiento del cultivo de arveja en Ipiales y Pupiales, Nariño."
)

st.divider()

# ==========================================
# FORMULARIO DE PREDICCION
# ==========================================

def crear_formulario(prefijo):

    col1, col2 = st.columns(2)

    with col1:
        municipio = st.selectbox(
            "Municipio",
            municipios,
            key=f"{prefijo}_municipio"
        )

        vereda = st.selectbox(
            "Vereda",
            veredas,
            key=f"{prefijo}_vereda"
        )

        temporada = st.selectbox(
            "Temporada",
            temporadas,
            key=f"{prefijo}_temporada"
        )

    with col2:
        variedad = st.selectbox(
            "Variedad de arveja",
            variedades,
            key=f"{prefijo}_variedad"
        )

        tipo_suelo = st.selectbox(
            "Tipo de suelo",
            tipos_suelo,
            key=f"{prefijo}_suelo"
        )

        mes = st.selectbox(
            "Mes de siembra",
            list(range(1, 13)),
            key=f"{prefijo}_mes"
        )

    return pd.DataFrame([{
        "Municipio": municipio,
        "Vereda": vereda,
        "Temporada": temporada,
        "Variedad": variedad,
        "Tipo_suelo": tipo_suelo,
        "Mes_siembra": mes
    }])

# ==========================================
# SECCIONES DE LA APLICACION
# ==========================================

tab1, tab2, tab3 = st.tabs([
    "🔍 Predicción",
    "📊 Comparar escenarios",
    "ℹ️ Información"
])

# ==========================================
# PREDICCION INDIVIDUAL
# ==========================================

with tab1:

    st.header("Predicción del rendimiento")

    st.write("Selecciona las características del cultivo:")

    datos = crear_formulario("principal")

    if st.button("Calcular rendimiento", type="primary"):

        try:
            prediccion = float(modelo.predict(datos)[0])

            st.success("Predicción calculada correctamente")

            st.metric(
                "Rendimiento estimado",
                f"{prediccion:.2f} t/ha"
            )

        except Exception as error:
            st.error(f"No fue posible realizar la predicción: {error}")

# ==========================================
# COMPARACION DE ESCENARIOS
# ==========================================

with tab2:

    st.header("Comparación de escenarios agrícolas")

    st.write(
        "Compara dos combinaciones de condiciones productivas "
        "utilizando el mismo modelo predictivo."
    )

    colA, colB = st.columns(2)

    with colA:
        st.subheader("Escenario A")
        datos_A = crear_formulario("A")

    with colB:
        st.subheader("Escenario B")
        datos_B = crear_formulario("B")

    
    if st.button("Comparar escenarios", type="primary"):

        try:
            pred_A = float(modelo.predict(datos_A)[0])
            pred_B = float(modelo.predict(datos_B)[0])

            diferencia = pred_B - pred_A

            col1, col2, col3 = st.columns(3)

            col1.metric("Escenario A", f"{pred_A:.2f} t/ha")
            col2.metric("Escenario B", f"{pred_B:.2f} t/ha")
            col3.metric("Diferencia B - A", f"{diferencia:+.2f} t/ha")

            grafico = pd.DataFrame({
                "Escenario": ["Escenario A", "Escenario B"],
                "Rendimiento estimado (t/ha)": [pred_A, pred_B]
            })

            st.bar_chart(
                grafico,
                x="Escenario",
                y="Rendimiento estimado (t/ha)"
            )

        except Exception as error:
            st.error(f"Error al comparar: {error}")

# ==========================================
# INFORMACION DEL PROYECTO
# ==========================================

with tab3:

    st.header("Acerca de ArvejaAI")

    st.write("""
    ArvejaAI es un proyecto de inteligencia artificial aplicada
    a la agricultura.

    Su objetivo es estimar el rendimiento del cultivo de arveja
    mediante un modelo de Machine Learning entrenado con datos
    históricos agrícolas de Ipiales y Pupiales, Nariño.

    **Algoritmo utilizado:** Gradient Boosting Regressor.

    **Variables predictoras:**
    - Municipio
    - Vereda
    - Temporada
    - Variedad
    - Tipo de suelo
    - Mes de siembra

    **Variable estimada:** Rendimiento en toneladas por hectárea.
    """)

    st.info(
        "Las predicciones son estimaciones del modelo y no "
        "garantizan el rendimiento real del cultivo."
    )
