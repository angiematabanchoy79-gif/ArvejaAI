
import streamlit as st
import pandas as pd
import joblib

# =====================================================
# 1. CONFIGURACION GENERAL
# =====================================================

st.set_page_config(
    page_title="ArvejaAI | Predicción agrícola",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================================================
# 2. ESTILOS VISUALES
# =====================================================

st.markdown("""
<style>

/* Fondo general */
.stApp {
    background-color: #F5F8F5;
}

/* Encabezados */
h1, h2, h3 {
    color: #174D32;
}

/* Barra lateral */
[data-testid="stSidebar"] {
    background-color: #E8F1E9;
}

/* Botones */
.stButton > button {
    background-color: #287A48;
    color: white;
    border-radius: 9px;
    border: none;
    padding: 0.55rem 1rem;
    font-weight: 600;
}

.stButton > button:hover {
    background-color: #174D32;
    color: white;
}

/* Métricas */
[data-testid="stMetric"] {
    background-color: white;
    border: 1px solid #DCE8DE;
    border-radius: 12px;
    padding: 16px;
}

/* Separadores */
hr {
    border-color: #DCE8DE;
}

</style>
""", unsafe_allow_html=True)

# =====================================================
# 3. CARGAR MODELO
# =====================================================

@st.cache_resource
def cargar_modelo():
    return joblib.load("ArvejaAI_modelo_rendimiento.pkl")

try:
    modelo = cargar_modelo()
except Exception as error:
    st.error("No fue posible cargar el modelo predictivo.")
    st.exception(error)
    st.stop()

# =====================================================
# 4. VARIABLES DEL MODELO
# =====================================================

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

# =====================================================
# 5. ENCABEZADO
# =====================================================

st.markdown("""
<div style="
    background: linear-gradient(110deg, #174D32, #287A48);
    padding: 28px;
    border-radius: 16px;
    margin-bottom: 20px;
">
    <h1 style="color:white; margin:0;">
        🌱 ArvejaAI
    </h1>
    <h3 style="color:#E1F0E3; margin-top:8px;">
        Sistema inteligente de predicción del rendimiento de arveja
    </h3>
    <p style="color:#F0F7F1; margin-bottom:0;">
        Inteligencia artificial aplicada a la agricultura de
        Ipiales y Pupiales, Nariño.
    </p>
</div>
""", unsafe_allow_html=True)

st.write(
    "Herramienta basada en Machine Learning para estimar "
    "el rendimiento del cultivo de arveja a partir de "
    "características productivas y datos históricos."
)

# =====================================================
# 6. FORMULARIO DE PREDICCION
# =====================================================

def crear_formulario(prefijo):

    st.markdown("#### 📍 Ubicación del cultivo")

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

    with col2:
        temporada = st.selectbox(
            "Temporada",
            temporadas,
            key=f"{prefijo}_temporada"
        )

    st.markdown("#### 🌿 Características productivas")

    col3, col4, col5 = st.columns(3)

    with col3:
        variedad = st.selectbox(
            "Variedad de arveja",
            variedades,
            key=f"{prefijo}_variedad"
        )

    with col4:
        tipo_suelo = st.selectbox(
            "Tipo de suelo",
            tipos_suelo,
            key=f"{prefijo}_suelo"
        )

    with col5:
        mes = st.selectbox(
            "Mes de siembra",
            list(range(1, 13)),
            format_func=lambda x: [
                "Enero", "Febrero", "Marzo", "Abril",
                "Mayo", "Junio", "Julio", "Agosto",
                "Septiembre", "Octubre", "Noviembre",
                "Diciembre"
            ][x - 1],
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

# =====================================================
# 7. PESTAÑAS PRINCIPALES
# =====================================================

tab1, tab2, tab3 = st.tabs([
    "🔍 Predicción",
    "📊 Comparar escenarios",
    "ℹ️ Proyecto"
])

# =====================================================
# 8. PREDICCION INDIVIDUAL
# =====================================================

with tab1:

    st.header("Predicción del rendimiento")

    st.write(
        "Ingresa las características del cultivo para "
        "obtener una estimación de su rendimiento."
    )

    datos = crear_formulario("principal")

    st.divider()

    if st.button(
        "🌱 Calcular rendimiento",
        type="primary",
        key="boton_prediccion"
    ):

        try:
            prediccion = float(modelo.predict(datos)[0])

            st.success("Predicción calculada correctamente")

            st.markdown("### Resultado de la predicción")

            col1, col2 = st.columns([1, 2])

            with col1:
                st.metric(
                    "Rendimiento estimado",
                    f"{prediccion:.2f} t/ha"
                )

            with col2:
                st.info(
                    "Este resultado corresponde a una estimación "
                    "generada por el modelo de Machine Learning "
                    "según las características seleccionadas."
                )

        except Exception as error:
            st.error(f"No fue posible realizar la predicción: {error}")

# =====================================================
# 9. COMPARACION DE ESCENARIOS
# =====================================================

with tab2:

    st.header("Comparación de escenarios agrícolas")

    st.write(
        "Evalúa dos combinaciones de características productivas "
        "y compara sus rendimientos estimados."
    )

    colA, colB = st.columns(2)

    with colA:
        st.markdown("### 🟢 Escenario A")
        datos_A = crear_formulario("A")

    with colB:
        st.markdown("### 🌿 Escenario B")
        datos_B = crear_formulario("B")

    st.divider()

    if st.button(
        "📊 Comparar escenarios",
        type="primary",
        key="boton_comparacion"
    ):

        try:
            pred_A = float(modelo.predict(datos_A)[0])
            pred_B = float(modelo.predict(datos_B)[0])

            diferencia = pred_B - pred_A

            st.markdown("### Resultados comparativos")

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Rendimiento escenario A",
                f"{pred_A:.2f} t/ha"
            )

            col2.metric(
                "Rendimiento escenario B",
                f"{pred_B:.2f} t/ha"
            )

            col3.metric(
                "Diferencia B - A",
                f"{diferencia:+.2f} t/ha"
            )

            grafico = pd.DataFrame({
                "Escenario": ["Escenario A", "Escenario B"],
                "Rendimiento estimado (t/ha)": [
                    pred_A, pred_B
                ]
            })

            st.markdown("### Gráfico comparativo")

            st.bar_chart(
                grafico,
                x="Escenario",
                y="Rendimiento estimado (t/ha)"
            )

            st.markdown("### Interpretación")

            if diferencia > 0:
                st.success(
                    f"El escenario B presenta una estimación "
                    f"{abs(diferencia):.2f} t/ha superior "
                    "a la del escenario A."
                )

            elif diferencia < 0:
                st.info(
                    f"El escenario A presenta una estimación "
                    f"{abs(diferencia):.2f} t/ha superior "
                    "a la del escenario B."
                )

            else:
                st.info(
                    "Los dos escenarios presentan el mismo "
                    "rendimiento estimado."
                )

            st.caption(
                "La diferencia representa una comparación de "
                "predicciones del modelo. No demuestra una "
                "relación causal entre las variables."
            )

        except Exception as error:
            st.error(f"Error al comparar los escenarios: {error}")

# =====================================================
# 10. INFORMACION DEL PROYECTO
# =====================================================

with tab3:

    st.header("Acerca de ArvejaAI")

    st.write("""
    ArvejaAI es un proyecto de inteligencia artificial aplicada
    a la agricultura, enfocado en la estimación del rendimiento
    del cultivo de arveja en los municipios de Ipiales y Pupiales,
    departamento de Nariño, Colombia.
    """)

    st.markdown("### 🎯 Objetivo")

    st.write(
        "Desarrollar una herramienta predictiva basada en datos "
        "históricos agrícolas que permita estimar el rendimiento "
        "del cultivo de arveja mediante técnicas de Machine Learning."
    )

    st.markdown("### 🤖 Modelo de Machine Learning")

    st.write("**Algoritmo utilizado:** Gradient Boosting Regressor.")

    st.markdown("### 📋 Variables predictoras")

    variables = pd.DataFrame({
        "Variable": [
            "Municipio",
            "Vereda",
            "Temporada",
            "Variedad",
            "Tipo de suelo",
            "Mes de siembra"
        ],
        "Descripción": [
            "Municipio donde se establece el cultivo.",
            "Vereda de ubicación del cultivo.",
            "Temporada agrícola.",
            "Variedad de arveja cultivada.",
            "Clasificación del tipo de suelo.",
            "Mes en el que se realiza la siembra."
        ]
    })

    st.dataframe(
        variables,
        use_container_width=True,
        hide_index=True
    )

    st.markdown("### 📈 Variable estimada")

    st.info(
        "Rendimiento del cultivo de arveja, expresado "
        "en toneladas por hectárea (t/ha)."
    )

    st.markdown("### ⚠️ Consideraciones")

    st.warning(
        "Las predicciones son estimaciones generadas por el modelo "
        "a partir de los datos históricos utilizados en su "
        "entrenamiento. No garantizan el rendimiento real del "
        "cultivo y deben interpretarse como información de apoyo."
    )

# =====================================================
# 11. PIE DE PAGINA
# =====================================================

st.divider()

st.markdown("""
<div style="text-align:center; padding:10px; color:#54715D;">
    <strong>🌱 ArvejaAI</strong><br>
    Inteligencia artificial aplicada a la agricultura<br>
    Ipiales y Pupiales · Nariño, Colombia
</div>
""", unsafe_allow_html=True)

