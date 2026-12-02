
import streamlit as st
import pandas as pd
import numpy as np
import joblib
import plotly.express as px
import shap

from io import BytesIO
from datetime import datetime

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)

from recomendaciones_arveja import BASE_CONOCIMIENTO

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
# 2. IDENTIDAD VISUAL Y ESTILOS AGTECH
# =====================================================

st.markdown("""
<style>
:root {
    --verde-oscuro: #174D35;
    --verde-principal: #2E8B57;
    --verde-claro: #EAF4EC;
    --fondo: #F5F7F5;
    --blanco: #FFFFFF;
    --texto: #26372D;
    --borde: #DCE8DE;
}

.stApp {
    background-color: var(--fondo);
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1450px;
}

h1, h2, h3 {
    color: var(--verde-oscuro);
    font-weight: 700;
}

p, label {
    color: var(--texto);
}

[data-testid="stSidebar"] {
    background-color: #EAF2EB;
    border-right: 1px solid var(--borde);
}

.stButton > button {
    background-color: var(--verde-oscuro) !important;
    color: #FFFFFF !important;
    border: 1px solid var(--verde-oscuro) !important;
    border-radius: 10px !important;
    padding: 0.65rem 1.5rem !important;
    font-weight: 700 !important;
    transition: all 0.2s ease;
}

.stButton > button:hover {
    background-color: var(--verde-principal) !important;
    color: #FFFFFF !important;
    border-color: var(--verde-principal) !important;
}

.stButton > button p,
.stButton > button span,
.stButton > button div {
    color: #FFFFFF !important;
}

.stButton > button:hover {
    background-color: var(--verde-oscuro);
    color: white;
    border: none;
}

[data-testid="stMetric"] {
    background-color: var(--blanco);
    border: 1px solid var(--borde);
    border-radius: 12px;
    padding: 16px;
    box-shadow: 0 2px 7px rgba(23, 77, 53, 0.05);
}

[data-testid="stMetricLabel"] {
    color: #587060;
    font-weight: 600;
}

[data-testid="stMetricValue"] {
    color: var(--verde-oscuro);
    font-weight: 700;
}

/* Navegación principal */
.stTabs [data-baseweb="tab-list"] {
    background-color: var(--verde-claro) !important;
    border-radius: 12px !important;
    padding: 6px !important;
    gap: 5px !important;
    border-bottom: none !important;
}

.stTabs [data-baseweb="tab"] {
    background-color: transparent !important;
    border-radius: 9px !important;
    color: var(--verde-oscuro) !important;
    font-weight: 600 !important;
    padding: 10px 14px !important;
    border: none !important;
}

.stTabs [data-baseweb="tab"] p {
    color: var(--verde-oscuro) !important;
}

.stTabs [aria-selected="true"] {
    background-color: var(--verde-oscuro) !important;
}

.stTabs [aria-selected="true"] p {
    color: #FFFFFF !important;
    font-weight: 700 !important;
}

.stTabs [data-baseweb="tab-highlight"] {
    background-color: var(--verde-principal) !important;
}

.stSelectbox div[data-baseweb="select"] > div,
.stTextInput input {
    border-radius: 8px;
}

hr {
    border-color: var(--borde);
}

[data-testid="stExpander"] {
    background-color: white;
    border: 1px solid var(--borde);
    border-radius: 10px;
}

[data-testid="stDataFrame"] {
    border: 1px solid var(--borde);
    border-radius: 10px;
}
/* Adaptación general para pantallas pequeñas */
@media (max-width: 768px) {

    .block-container {
        padding-top: 1rem;
        padding-bottom: 1rem;
        padding-left: 1rem;
        padding-right: 1rem;
    }

    h1 {
        font-size: 1.9rem !important;
    }

    h2 {
        font-size: 1.4rem !important;
    }

    h3 {
        font-size: 1.05rem !important;
    }

    .stTabs [data-baseweb="tab-list"] {
        gap: 3px !important;
        overflow-x: auto !important;
        flex-wrap: nowrap !important;
    }

    .stTabs [data-baseweb="tab"] {
        padding: 8px 10px !important;
        white-space: nowrap !important;
        font-size: 0.82rem !important;
    }

    [data-testid="stMetric"] {
        padding: 10px;
    }
}
</style>
""", unsafe_allow_html=True)

# =====================================================
# 3. ENCABEZADO PRINCIPAL - ARVEJAAI
# =====================================================

st.markdown("""
<div style="background: linear-gradient(120deg, #174D35, #2E8B57); padding: 30px; border-radius: 15px; color: white; margin-bottom: 35px;">
    <h1 style="color: #FFFFFF; font-size: 2.5rem; font-weight: 700; margin-bottom: 10px;">
    🌿 ArvejaAI
    </h1>
    <p style="color: #D6EBDD; font-size: 0.75rem; letter-spacing: 2px; font-weight: 600; margin-top: 0;">
    🌾 AGRICULTURA INTELIGENTE
    </p>
    <h3 style="color: #FFFFFF; font-size: 1.25rem; font-weight: 600; margin-top: 18px; margin-bottom: 10px;">
    📈 Sistema de estimación del rendimiento agrícola
    </h3>
    <p style="
    color: #E5F2E8;
    font-size: 0.95rem;
    margin-top: 5px;
    margin-bottom: 0;
">
    📍 Ipiales y Pupiales, Nariño, Colombia
</p>
    <div style="margin-top: 20px; display: flex; flex-wrap: wrap; gap: 10px;">
    <span style="background-color: rgba(255,255,255,0.16); color: white; padding: 8px 14px; border-radius: 20px; font-size: 13px;">🌱 Cultivo de arveja</span>
    <span style="background-color: rgba(255,255,255,0.16); color: white; padding: 8px 14px; border-radius: 20px; font-size: 13px;">🤖 Inteligencia artificial</span>
    <span style="background-color: rgba(255,255,255,0.16); color: white; padding: 8px 14px; border-radius: 20px; font-size: 13px;">📊 Análisis de datos</span>
</div>

</div>
""", unsafe_allow_html=True)


# =====================================================
# FUNCIONES PARA EXPORTAR RESULTADOS
# =====================================================

def generar_excel(datos, resultados, titulo, caracteristicas=None):

    salida = BytesIO()

    with pd.ExcelWriter(salida, engine="openpyxl") as writer:

        datos.to_excel(
            writer,
            sheet_name="Datos del cultivo",
            index=False
        )

        resultados.to_excel(
            writer,
            sheet_name="Resultados",
            index=False
        )

        # Hoja adicional de características comparadas
        if caracteristicas is not None:
            caracteristicas.to_excel(
                writer,
                sheet_name="Características",
                index=False
            )

        # Mejorar presentación de las hojas
        for hoja in writer.sheets.values():
            hoja.freeze_panes = "A2"

            for columna in hoja.columns:
                longitud = max(
                    len(str(celda.value or ""))
                    for celda in columna
                )

                letra = columna[0].column_letter
                hoja.column_dimensions[letra].width = min(
                    longitud + 4, 40
                )

    salida.seek(0)
    return salida.getvalue()

def generar_pdf(datos, resultados, titulo):

    salida = BytesIO()

    documento = SimpleDocTemplate(
        salida,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=45,
        bottomMargin=45
    )

    estilos = getSampleStyleSheet()

    verde_oscuro = colors.HexColor("#174D32")
    verde = colors.HexColor("#287A48")
    verde_claro = colors.HexColor("#EAF3EC")
    gris = colors.HexColor("#F4F6F4")
    gris_texto = colors.HexColor("#53635A")

    estilo_titulo = ParagraphStyle(
        "TituloArvejaAI",
        parent=estilos["Title"],
        fontName="Helvetica-Bold",
        fontSize=25,
        leading=30,
        textColor=verde_oscuro,
        alignment=TA_CENTER,
        spaceAfter=5
    )

    estilo_subtitulo = ParagraphStyle(
        "SubtituloArvejaAI",
        parent=estilos["Normal"],
        fontSize=10,
        leading=15,
        textColor=gris_texto,
        alignment=TA_CENTER,
        spaceAfter=15
    )

    estilo_seccion = ParagraphStyle(
        "SeccionArvejaAI",
        parent=estilos["Heading2"],
        fontName="Helvetica-Bold",
        fontSize=13,
        textColor=verde,
        spaceBefore=16,
        spaceAfter=8
    )

    estilo_nota = ParagraphStyle(
        "NotaArvejaAI",
        parent=estilos["Normal"],
        fontSize=9,
        leading=13,
        textColor=gris_texto
    )

    contenido = []

    # ENCABEZADO
    encabezado = Table(
        [[Paragraph("ArvejaAI", estilo_titulo)]],
        colWidths=[515]
    )

    encabezado.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), verde_claro),
        ("BOX", (0, 0), (-1, -1), 1, verde),
        ("TOPPADDING", (0, 0), (-1, -1), 18),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 18),
    ]))

    contenido.append(encabezado)
    contenido.append(Spacer(1, 12))

    contenido.append(
        Paragraph(
            "SISTEMA INTELIGENTE DE PREDICCIÓN DEL RENDIMIENTO DE ARVEJA",
            estilo_subtitulo
        )
    )

    contenido.append(
        Paragraph(titulo, estilo_seccion)
    )

    contenido.append(
        Paragraph(
            f"<b>Fecha de generación:</b> "
            f"{datetime.now().strftime('%d/%m/%Y - %H:%M')}",
            estilos["Normal"]
        )
    )

    # DATOS DEL CULTIVO
    contenido.append(
        Paragraph("1. Características del cultivo", estilo_seccion)
    )

    datos_tabla = [["Variable", "Valor"]]

    for _, fila in datos.iterrows():
        for variable, valor in fila.items():
            datos_tabla.append([
                str(variable),
                str(valor)
            ])

    tabla_datos = Table(
        datos_tabla,
        colWidths=[230, 285],
        repeatRows=1
    )

    tabla_datos.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), verde_oscuro),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("BACKGROUND", (0, 1), (-1, -1), gris),
        ("TEXTCOLOR", (0, 1), (-1, -1), verde_oscuro),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#D5E1D7")),
        ("PADDING", (0, 0), (-1, -1), 8),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ]))

    contenido.append(tabla_datos)

    # RESULTADOS
    contenido.append(
        Paragraph("2. Resultados de la predicción", estilo_seccion)
    )

    tabla_resultados = [
        [str(columna) for columna in resultados.columns]
    ]

    for _, fila in resultados.iterrows():
        tabla_resultados.append([
            str(valor) for valor in fila
        ])

    tabla_resultados_pdf = Table(
        tabla_resultados,
        repeatRows=1,
        hAlign="CENTER"
    )

    tabla_resultados_pdf.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), verde),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("BACKGROUND", (0, 1), (-1, -1), verde_claro),
        ("TEXTCOLOR", (0, 1), (-1, -1), verde_oscuro),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#D5E1D7")),
        ("PADDING", (0, 0), (-1, -1), 8),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ]))

    contenido.append(tabla_resultados_pdf)

    
    # GRÁFICO PARA COMPARACIÓN DE ESCENARIOS
    if (
        len(resultados) >= 2
        and "Rendimiento estimado (t/ha)" in resultados.columns
    ):

        from reportlab.graphics.shapes import Drawing
        from reportlab.graphics.charts.barcharts import VerticalBarChart

        valores = resultados[
            "Rendimiento estimado (t/ha)"
        ].tolist()

        nombres = resultados["Escenario"].astype(str).tolist()

        grafico = Drawing(450, 230)

        barras = VerticalBarChart()
        barras.x = 55
        barras.y = 45
        barras.width = 350
        barras.height = 145

        barras.data = [valores]
        barras.categoryAxis.categoryNames = nombres
        barras.categoryAxis.labels.fontSize = 10
        barras.valueAxis.valueMin = 0
        barras.valueAxis.labels.fontSize = 9

        barras.bars[0].fillColor = colors.HexColor("#287A48")
        barras.bars[0].strokeColor = colors.HexColor("#174D32")

        grafico.add(barras)

        contenido.append(
            Paragraph(
                "3. Comparación gráfica de escenarios",
                estilo_seccion
            )
        )

        contenido.append(grafico)

    contenido.append(Spacer(1, 18))

    # NOTA METODOLÓGICA
    nota = Table(
        [[Paragraph(
            "<b>Consideraciones:</b> Los resultados presentados "
            "son estimaciones generadas mediante un modelo de "
            "Machine Learning entrenado con datos históricos. "
            "No representan garantías del rendimiento real del "
            "cultivo ni demuestran relaciones de causa y efecto. "
            "Su interpretación debe considerar las condiciones "
            "particulares de cada sistema productivo.",
            estilo_nota
        )]],
        colWidths=[515]
    )

    nota.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), verde_claro),
        ("BOX", (0, 0), (-1, -1), 0.8, verde),
        ("PADDING", (0, 0), (-1, -1), 12),
    ]))

    contenido.append(nota)
    contenido.append(Spacer(1, 15))

    contenido.append(
        Paragraph(
            "<b>ArvejaAI</b> | Proyecto de inteligencia artificial "
            "aplicada a la agricultura<br/>"
            "Ipiales y Pupiales, Nariño, Colombia",
            estilo_subtitulo
        )
    )

    # PIE DE PÁGINA
    def pie_pagina(canvas, documento):
        canvas.saveState()
        canvas.setStrokeColor(verde)
        canvas.line(40, 32, 555, 32)
        canvas.setFont("Helvetica", 8)
        canvas.setFillColor(gris_texto)
        canvas.drawString(40, 20, "ArvejaAI | Informe de predicción")
        canvas.drawRightString(
            555, 20, f"Página {documento.page}"
        )
        canvas.restoreState()

    documento.build(
        contenido,
        onFirstPage=pie_pagina,
        onLaterPages=pie_pagina
    )

    salida.seek(0)

    return salida.getvalue()



# =====================================================
# 3. CARGAR MODELO
# =====================================================

@st.cache_resource
def cargar_modelo():
    return joblib.load(
        "ArvejaAI_modelo_rendimiento_final.pkl"
    )


# =====================================================
# 4. CARGAR BASE DE DATOS HISTÓRICA
# =====================================================

@st.cache_data
def cargar_datos_historicos():
    datos = pd.read_excel(
        "Base_datos_ArvejaAI.xlsx"
    )
    return datos

@st.cache_data
def cargar_rendimientos_evaluacion():
    rendimientos = joblib.load(
        "rendimientos_evaluacion.pkl"
    )
    return rendimientos

# =====================================================
# 5. VERIFICAR BASE DE DATOS
# =====================================================

try:
    datos_historicos = cargar_datos_historicos()

    # Verificar registros duplicados
    duplicados = datos_historicos.duplicated().sum()

    # Verificar datos faltantes
    faltantes = datos_historicos.isnull().sum()
    total_faltantes = faltantes.sum()

    # Revisar categorías registradas
    categorias = {}

    for columna in [
        "Municipio",
        "Vereda",
        "Temporada",
        "Variedad",
        "Tipo_suelo",
        "Mes_siembra"
    ]:
        categorias[columna] = sorted(
            datos_historicos[columna].dropna().unique()
        )

    # Revisar rendimiento histórico
    if "Rendimiento_t_ha" not in datos_historicos.columns:
        raise ValueError(
            "No se encontró la columna Rendimiento_t_ha."
        )

    rendimiento = datos_historicos["Rendimiento_t_ha"]

except Exception as error:
    st.error(
        "No fue posible cargar o verificar la base de datos agrícola."
    )
    st.exception(error)
    st.stop()

# =====================================================
# 6. CARGAR MODELO PREDICTIVO
# =====================================================

try:
    modelo = cargar_modelo()

except Exception as error:
    st.error(
        "No fue posible cargar el modelo predictivo."
    )
    st.exception(error)
    st.stop()

    st.write("Tipo de modelo:", type(modelo).__name__)

# =====================================================
# 7. CARGAR RENDIMIENTOS DEL CONJUNTO DE EVALUACIÓN
# =====================================================

try:
    rendimientos_evaluacion = cargar_rendimientos_evaluacion()
except Exception as error:
    st.error(
        "No fue posible cargar los rendimientos del conjunto de evaluación."
    )
    st.exception(error)
    st.stop()

# =====================================================
# HISTORIAL TEMPORAL DE PREDICCIONES
# =====================================================

if "historial_predicciones" not in st.session_state:
    st.session_state.historial_predicciones = []

# =====================================================
# 4. VARIABLES DEL MODELO
# =====================================================

municipios = sorted(
    datos_historicos["Municipio"]
    .dropna()
    .unique()
    .tolist()
)

# Obtener las veredas correspondientes a cada municipio
veredas_por_municipio = (
    datos_historicos[
        ["Municipio", "Vereda"]
    ]
    .dropna()
    .drop_duplicates()
    .groupby("Municipio")["Vereda"]
    .apply(lambda x: sorted(x.unique()))
    .to_dict()
)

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
# 6. FORMULARIO DE PREDICCION
# =====================================================

def crear_formulario(prefijo):
    st.markdown("""
    <div style="
        background-color: #EAF4EC;
        padding: 12px 16px;
        border-left: 5px solid #2E8B57;
        border-radius: 8px;
        margin: 15px 0 12px 0;
    ">
        <span style="font-size: 18px; font-weight: 700; color: #174D35;">
            📍 Ubicación del cultivo
        </span>
        <p style="color: #557363; font-size: 13px; margin: 4px 0 0 0;">
            Selecciona el municipio, la vereda y la temporada agrícola.
        </p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        municipio = st.selectbox(
            "Municipio",
            municipios,
            key=f"{prefijo}_municipio"
        )

        opciones_veredas = veredas_por_municipio.get(
            municipio, []
        )

        if not opciones_veredas:
            st.warning(
                "No hay veredas registradas para este municipio."
            )
            vereda = None
        else:
            vereda = st.selectbox(
                "Vereda",
                opciones_veredas,
                key=f"{prefijo}_vereda"
            )

    with col2:
        temporada = st.selectbox(
            "Temporada",
            temporadas,
            key=f"{prefijo}_temporada"
        )

    st.markdown("""
<div style="
    background-color: #EAF4EC;
    padding: 12px 16px;
    border-left: 5px solid #2E8B57;
    border-radius: 8px;
    margin: 20px 0 12px 0;
">
    <span style="font-size: 18px; font-weight: 700; color: #174D35;">
        🌿 Características productivas
    </span>
    <p style="color: #557363; font-size: 13px; margin: 4px 0 0 0;">
        Define las condiciones del cultivo para estimar su rendimiento.
    </p>
</div>
""", unsafe_allow_html=True)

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

        if mes in [2, 3]:
            st.warning(
                "⚠️ La base de datos contiene pocos registros "
                "para el mes de siembra seleccionado. "
                "La predicción puede tener menor respaldo "
                "en los datos históricos."
            )

        elif mes in [4, 5, 6, 7, 9, 11, 12]:
            st.error(
                "⚠️ La base de datos no contiene registros "
                "para este mes de siembra. La predicción "
                "se realiza con información de otros meses "
                "y debe interpretarse con especial cautela."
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
# FUNCION: RECOMENDACIONES AGRONOMICAS
# =====================================================

def generar_recomendaciones(datos, rendimiento):

    recomendaciones = []

    municipio = datos["Municipio"].iloc[0]
    variedad = datos["Variedad"].iloc[0]
    tipo_suelo = datos["Tipo_suelo"].iloc[0]
    mes = int(datos["Mes_siembra"].iloc[0])

    # Obtener el nombre del mes
    nombres_meses = [
        "Enero", "Febrero", "Marzo", "Abril",
        "Mayo", "Junio", "Julio", "Agosto",
        "Septiembre", "Octubre", "Noviembre", "Diciembre"
    ]

    nombre_mes = nombres_meses[mes - 1]

    # 1. Ubicación
    recomendaciones.append(
        f"**Ubicación:** considera las condiciones climáticas "
        f"y agrícolas particulares de {municipio}."
    )

    # 2. Variedad
    ficha_variedad = BASE_CONOCIMIENTO["variedades"].get(variedad)

    if ficha_variedad:
        recomendaciones.append(
            f"**Variedad: {variedad}.** "
            f"{ficha_variedad['descripcion']} "
            f"{ficha_variedad['manejo']}"
        )
    else:
        recomendaciones.append(
            f"**Variedad:** no existe una ficha específica "
            f"para {variedad} en la base de conocimiento."
        )

    # 3. Tipo de suelo
    ficha_suelo = BASE_CONOCIMIENTO["suelos"].get(tipo_suelo)

    if ficha_suelo:
        recomendaciones.append(
            f"**Suelo: {tipo_suelo}.** "
            f"{ficha_suelo['caracteristicas']} "
            f"{ficha_suelo['manejo']}"
        )

    # 4. Época de siembra
    ficha_siembra = BASE_CONOCIMIENTO["siembra"].get(nombre_mes)

    if ficha_siembra:
        recomendaciones.append(
            f"**Época de siembra: {nombre_mes}.** "
            f"{ficha_siembra['recomendacion']}"
        )
        

    # 7. Seguimiento del rendimiento
    if rendimiento < 5:

        recomendaciones.append(
            "**Seguimiento del rendimiento:** la estimación "
            f"de {rendimiento:.2f} t/ha se encuentra por debajo "
            "de 5 t/ha. Se recomienda revisar los registros "
            "de manejo, las condiciones del cultivo y los "
            "resultados reales de producción."
        )

    elif rendimiento < 7:

        recomendaciones.append(
            "**Seguimiento del rendimiento:** la estimación "
            f"de {rendimiento:.2f} t/ha se encuentra entre "
            "5 y 7 t/ha. Es conveniente registrar las prácticas "
            "de manejo y comparar posteriormente la estimación "
            "con la producción obtenida."
        )

    else:

        recomendaciones.append(
            "**Seguimiento del rendimiento:** la estimación "
            f"de {rendimiento:.2f} t/ha es igual o superior "
            "a 7 t/ha. Se recomienda documentar las prácticas "
            "de manejo y verificar el resultado con los datos "
            "reales de cosecha."
        )

    
    return recomendaciones
    

# =====================================================
# 7. PESTAÑAS PRINCIPALES
# =====================================================

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "🔍 Predicción",
    "📊 Comparar escenarios",
    "ℹ️ Proyecto",
    "📚 Historial",
    "🌱 Explorador agrícola"
])

# =====================================================
# 8. PREDICCION INDIVIDUAL
# =====================================================

with tab1:

    st.markdown("""
    <div style="
        background: linear-gradient(120deg, #174D35, #2E8B57);
        padding: 18px 24px;
        border-radius: 12px;
        margin-bottom: 18px;
    ">
        <h3 style="
            color: #FFFFFF;
            margin: 0;
            font-size: 1.25rem;
        ">
            🔍 Predicción del rendimiento
        </h3>
        <p style="
            color: #E5F2E8;
            margin: 6px 0 0 0;
            font-size: 0.9rem;
        ">
            Estimación del rendimiento del cultivo de arveja
        </p>
    </div>
    """, unsafe_allow_html=True)

    datos = crear_formulario("principal")

    st.divider()
    
    if st.button(
        "🌱 Calcular rendimiento",
        type="primary",
        key="boton_prediccion"
    ):

        try:
            prediccion = float(modelo.predict(datos)[0])

            # Guardar predicción en el historial
            registro = datos.copy()

            registro["Fecha y hora"] = datetime.now().strftime(
                "%d/%m/%Y %H:%M:%S"
            )

            registro["Rendimiento estimado (t/ha)"] = round(
                prediccion, 2
            )

            st.session_state.historial_predicciones.append(
                registro
            )

            st.success("Predicción calculada correctamente")

            
            # Resultado principal
            st.markdown("""
            <div style="
                background: linear-gradient(120deg, #EAF4EC, #F5FAF5);
                border: 1px solid #D3E7D8;
                border-left: 6px solid #2E8B57;
                border-radius: 14px;
                padding: 20px 24px;
                margin: 18px 0;
            ">
                <p style="
                    color: #557363;
                    font-size: 0.85rem;
                    font-weight: 600;
                    margin: 0 0 5px 0;
                ">🌱 RESULTADO DE LA PREDICCIÓN</p>
                <p style="
                    color: #174D35;
                    font-size: 1.1rem;
                    margin: 0;
                ">Estimación del rendimiento del cultivo de arveja</p>
            </div>
            """, unsafe_allow_html=True)

            col1, col2 = st.columns([1, 2], gap="medium")

            with col1:
                st.metric(
                    label="🌾 Rendimiento estimado",
                    value=f"{prediccion:.2f} t/ha"
                )

            with col2:
                st.markdown("#### 📊 ¿Qué significa este resultado?")

                st.write(
                    f"Para las características seleccionadas, "
                    f"el modelo estima un rendimiento de "
                    f"**{prediccion:.2f} toneladas por hectárea**."
                )

                st.caption(
                    "Es una estimación del modelo, no una garantía "
                    "de la producción que se obtendrá en campo."
                )

                
            
            # Escala visual del rendimiento
            st.markdown("""
            <div style="
                background-color: #EAF4EC;
                border-left: 5px solid #2E8B57;
                border-radius: 10px;
                padding: 12px 18px;
                margin: 18px 0 12px 0;
            ">
                <p style="
                    color: #174D35;
                    font-size: 1.1rem;
                    font-weight: 700;
                    margin: 0;
                ">📈 Escala visual del rendimiento</p>
                <p style="
                    color: #557363;
                    font-size: 0.85rem;
                    margin: 4px 0 0 0;
                ">Representación del resultado estimado en toneladas por hectárea</p>
            </div>
            """, unsafe_allow_html=True)

            escala_maxima = 10.0

            st.caption(
                "Escala visual de 0 a 10 t/ha. "
                "La barra facilita la lectura del resultado, "
                "pero no representa una clasificación agronómica."
            )

            valor_visual = min(
                max(prediccion, 0),
                escala_maxima
            )

            porcentaje = (valor_visual / escala_maxima) * 100

            st.markdown(
                f"""
                <div style="
                    width: 100%;
                    background-color: #DCE8DE;
                    border-radius: 12px;
                    height: 24px;
                    overflow: hidden;
                    margin: 10px 0 5px 0;
                ">
                    <div style="
                        width: {porcentaje:.2f}%;
                        background: linear-gradient(
                            90deg,
                            #174D35,
                            #2E8B57
                        );
                        height: 24px;
                        border-radius: 12px;
                        transition: width 0.5s ease;
                    "></div>
                </div>
                """,
                unsafe_allow_html=True
            )

            col_escala1, col_escala2 = st.columns(2)

            with col_escala1:
                st.caption("0 t/ha")

            with col_escala2:
                st.markdown(
                    "<div style='text-align: right;'>"
                    "<span style='color: #557363; font-size: 0.85rem;'>"
                    "10 t/ha"
                    "</span></div>",
                    unsafe_allow_html=True
                )

            
            
            # Conversión del rendimiento a kg/ha
            rendimiento_kg = prediccion * 1000

            st.markdown("""
            <div style="
                background-color: #EAF4EC;
                border-left: 5px solid #2E8B57;
                border-radius: 10px;
                padding: 12px 18px;
                margin: 20px 0 10px 0;
            ">
                <p style="
                    color: #174D35;
                    font-size: 1.1rem;
                    font-weight: 700;
                    margin: 0;
                ">🌾 Interpretación del rendimiento</p>
                <p style="
                    color: #557363;
                    font-size: 0.85rem;
                    margin: 4px 0 0 0;
                ">Equivalencia de producción por hectárea</p>
            </div>
            """, unsafe_allow_html=True)

            st.metric(
                label="Producción equivalente",
                value=f"{rendimiento_kg:,.0f} kg/ha"
            )

            
            
            # Comparación con el promedio de la base de datos
            promedio_historico = datos_historicos["Rendimiento_t_ha"].mean()

            st.markdown("""
            <div style="
                background-color: #EAF4EC;
                border-left: 5px solid #2E8B57;
                border-radius: 10px;
                padding: 12px 18px;
                margin: 20px 0 12px 0;
            ">
                <p style="
                    color: #174D35;
                    font-size: 1.1rem;
                    font-weight: 700;
                    margin: 0;
                ">📊 Comparación con el promedio histórico</p>
                <p style="
                    color: #557363;
                    font-size: 0.85rem;
                    margin: 4px 0 0 0;
                ">Referencia basada en los registros de la base de datos del proyecto</p>
            </div>
            """, unsafe_allow_html=True)

            col_prom1, col_prom2 = st.columns(2)

            with col_prom1:
                st.metric(
                    label="Rendimiento estimado",
                    value=f"{prediccion:.2f} t/ha"
                )

            with col_prom2:
                st.metric(
                    label="Promedio histórico",
                    value=f"{promedio_historico:.2f} t/ha"
                )

            if prediccion > promedio_historico:
                st.success(
                    f"La predicción se encuentra por encima "
                    f"del promedio de referencia de "
                    f"{promedio_historico:.2f} t/ha de la "
                    f"base de datos del proyecto."
                )

            elif prediccion < promedio_historico:
                st.info(
                    f"La predicción se encuentra por debajo "
                    f"del promedio de referencia de "
                    f"{promedio_historico:.2f} t/ha de la "
                    f"base de datos del proyecto."
                )

            else:
                st.info(
                    "La predicción coincide con el promedio "
                    "de referencia de la base de datos."
                )

            st.caption(
                "La comparación es descriptiva y utiliza el promedio "
                "de los registros disponibles en la base de datos."
            )

            st.warning(
                "⚠️ **Importante:** este resultado es una estimación "
                "generada por un modelo de aprendizaje automático. "
                "Su comportamiento depende de la información utilizada "
                "para entrenarlo y de las características ingresadas. "
                "La base de datos del proyecto fue organizada a partir "
                "de información reportada sobre variedades y algunos "
                "datos históricos, posteriormente adaptados para fines "
                "académicos y experimentales. Por ello, la predicción "
                "es orientativa y requiere validación con registros "
                "reales de producción antes de utilizarse para tomar "
                "decisiones agronómicas."
            )

            
            # Recomendaciones agronómicas

            st.markdown("""
            <div style="
                background-color: #EAF4EC;
                border-left: 5px solid #2E8B57;
                border-radius: 10px;
                padding: 14px 18px;
                margin: 22px 0 15px 0;
            ">
                <p style="
                    color: #174D35;
                    font-size: 1.2rem;
                    font-weight: 700;
                    margin: 0;
                ">🌱 Recomendaciones agronómicas</p>
                <p style="
                    color: #557363;
                    font-size: 0.88rem;
                    margin: 4px 0 0 0;
                ">Orientaciones para el manejo sanitario y productivo del cultivo de arveja</p>
            </div>
            """, unsafe_allow_html=True)

            # Información sanitaria del cultivo
            sanidad = BASE_CONOCIMIENTO["sanidad_vegetal"]

            with st.expander("🐛 Manejo integrado de plagas"):

                for plaga in sanidad["plagas"].values():

                    st.markdown(
                        f"### {plaga['nombre']} "
                        f"({plaga['nombre_cientifico']})"
                    )

                    st.write(
                        "**Identificación:**",
                        plaga["identificacion"]
                    )

                    st.write(
                        "**Daños:**",
                        plaga["danos"]
                    )

                    st.write(
                        "**Monitoreo:**",
                        plaga["monitoreo"]
                    )

                    st.write(
                        "**Manejo integrado:**",
                        plaga["manejo"]
                    )

                    st.caption(
                        f"Fuente: {plaga['fuente']}"
                    )

                    st.divider()

            with st.expander("🦠 Manejo integrado de enfermedades"):

                for enfermedad in sanidad["enfermedades"].values():

                    st.markdown(
                        f"### {enfermedad['nombre']} "
                        f"({enfermedad['nombre_cientifico']})"
                    )

                    st.write(
                        "**Identificación:**",
                        enfermedad["identificacion"]
                    )

                    st.write(
                        "**Síntomas:**",
                        enfermedad["sintomas"]
                    )

                    st.write(
                        "**Condiciones favorables:**",
                        enfermedad["condiciones_favorables"]
                    )

                    st.write(
                        "**Daños:**",
                        enfermedad["danos"]
                    )

                    st.write(
                        "**Monitoreo:**",
                        enfermedad["monitoreo"]
                    )

                    st.write(
                        "**Manejo integrado:**",
                        enfermedad["manejo"]
                    )

                    st.caption(
                        f"Fuente: {enfermedad['fuente']}"
                    )

                    st.divider()

            
            # Recomendaciones generadas según la predicción
            recomendaciones = generar_recomendaciones(
                datos,
                prediccion
            )

            st.markdown("""
            <div style="
                background-color: #EAF4EC;
                border-left: 5px solid #2E8B57;
                border-radius: 10px;
                padding: 12px 18px;
                margin: 20px 0 12px 0;
            ">
                <p style="
                    color: #174D35;
                    font-size: 1.1rem;
                    font-weight: 700;
                    margin: 0;
                ">💡 Recomendaciones para el cultivo</p>
                <p style="
                    color: #557363;
                    font-size: 0.85rem;
                    margin: 4px 0 0 0;
                ">Orientaciones generadas a partir de las características ingresadas y la estimación del modelo</p>
            </div>
            """, unsafe_allow_html=True)

            for recomendacion in recomendaciones:
                st.markdown(f"- {recomendacion}")

            
            # Manejo productivo
            manejo = BASE_CONOCIMIENTO["manejo_productivo"]

            st.markdown("""
            <div style="
                background-color: #EAF4EC;
                border-left: 5px solid #2E8B57;
                border-radius: 10px;
                padding: 12px 18px;
                margin: 20px 0 12px 0;
            ">
                <p style="
                    color: #174D35;
                    font-size: 1.1rem;
                    font-weight: 700;
                    margin: 0;
                ">🌱 Manejo productivo del cultivo</p>
                <p style="
                    color: #557363;
                    font-size: 0.85rem;
                    margin: 4px 0 0 0;
                ">Prácticas para apoyar el desarrollo y la productividad de la arveja</p>
            </div>
            """, unsafe_allow_html=True)

            with st.expander("🌿 Consultar recomendaciones de manejo productivo"):

                for componente, informacion in manejo.items():

                    nombre = componente.replace(
                        "_", " "
                    ).capitalize()

                    st.markdown(f"**{nombre}:**")

                    st.write(
                        informacion["recomendacion"]
                    )

                    st.divider()

            

            # Sistemas de producción
            sistemas = BASE_CONOCIMIENTO["sistemas_produccion"]

            with st.expander("🚜 Sistemas de producción"):

                for sistema in sistemas.values():

                    st.markdown(f"### {sistema['nombre']}")

                    st.write(sistema["objetivo"])

                    st.markdown("**Actividades de monitoreo:**")

                    for actividad in sistema["monitoreo"]:
                        st.markdown(f"- {actividad}")

                    st.divider()
                    
            
            # Comparación descriptiva con el conjunto de evaluación
            st.markdown("""
            <div style="
                background-color: #EAF4EC;
                border-left: 5px solid #2E8B57;
                border-radius: 10px;
                padding: 12px 18px;
                margin: 20px 0 12px 0;
            ">
                <p style="
                    color: #174D35;
                    font-size: 1.1rem;
                    font-weight: 700;
                    margin: 0;
                ">📊 Referencia del conjunto de evaluación</p>
                <p style="
                    color: #557363;
                    font-size: 0.85rem;
                    margin: 4px 0 0 0;
                ">Comparación descriptiva con los registros utilizados para evaluar el modelo</p>
            </div>
            """, unsafe_allow_html=True)

            st.caption(
                "Este apartado compara la predicción con los valores "
                "observados en los datos de evaluación del modelo. "
                "No indica si el rendimiento es bueno o malo."
            )

            limite_inferior = rendimientos_evaluacion.min()
            limite_superior = rendimientos_evaluacion.max()

            col_rango1, col_rango2 = st.columns(2)

            with col_rango1:
                st.metric(
                    label="Límite inferior observado",
                    value=f"{limite_inferior:.2f} t/ha"
                )

            with col_rango2:
                st.metric(
                    label="Límite superior observado",
                    value=f"{limite_superior:.2f} t/ha"
                )

            st.write(
                f"En el conjunto de evaluación utilizado para revisar "
                f"el modelo, los rendimientos observados estuvieron "
                f"entre **{limite_inferior:.2f} y "
                f"{limite_superior:.2f} t/ha**."
            )

            if prediccion < limite_inferior:
                st.info(
                    "La estimación se encuentra por debajo del rango "
                    "observado en el conjunto de evaluación."
                )

            elif prediccion > limite_superior:
                st.info(
                    "La estimación se encuentra por encima del rango "
                    "observado en el conjunto de evaluación."
                )

            else:
                st.success(
                    "La estimación se encuentra dentro del rango "
                    "observado en el conjunto de evaluación."
                )

            st.caption(
                "Este rango es una referencia descriptiva de 24 registros "
                "de evaluación. No representa un intervalo de confianza, "
                "un rendimiento óptimo ni un límite biológico del cultivo."
            )


            
            # Resumen de las características ingresadas
            st.markdown("""
            <div style="
                background-color: #EAF4EC;
                border-left: 5px solid #2E8B57;
                border-radius: 10px;
                padding: 12px 18px;
                margin: 20px 0 12px 0;
            ">
                <p style="
                    color: #174D35;
                    font-size: 1.1rem;
                    font-weight: 700;
                    margin: 0;
                ">📋 Resumen del cultivo</p>
                <p style="
                    color: #557363;
                    font-size: 0.85rem;
                    margin: 4px 0 0 0;
                ">Características utilizadas para generar la predicción</p>
            </div>
            """, unsafe_allow_html=True)

            resumen = datos.copy()

            resumen["Mes_siembra"] = resumen["Mes_siembra"].map({
                1: "Enero", 2: "Febrero", 3: "Marzo",
                4: "Abril", 5: "Mayo", 6: "Junio",
                7: "Julio", 8: "Agosto",
                9: "Septiembre", 10: "Octubre",
                11: "Noviembre", 12: "Diciembre"
            })

            resumen = resumen.T.reset_index()
            resumen.columns = ["Característica", "Valor"]

            st.dataframe(
                resumen,
                use_container_width=True,
                hide_index=True
            )


            # Advertencia metodológica
            st.info(
                "ArvejaAI utiliza una base de datos organizada a partir "
                "de información reportada sobre variedades y algunos "
                "datos históricos, adaptados para fines académicos y "
                "experimentales. Las predicciones son orientativas y "
                "requieren validación con registros reales de producción "
                "de Ipiales y Pupiales."
            )

            
            # Preparar resultados para los archivos
            resultados_individuales = pd.DataFrame({
                "Resultado": ["Rendimiento estimado"],
                "Valor (t/ha)": [round(prediccion, 2)]
            })

            # Descargas
            st.markdown("""
            <div style="
                background-color: #EAF4EC;
                border-left: 5px solid #2E8B57;
                border-radius: 10px;
                padding: 12px 18px;
                margin: 22px 0 15px 0;
            ">
                <p style="
                    color: #174D35;
                    font-size: 1.1rem;
                    font-weight: 700;
                    margin: 0;
                ">📥 Descargar informe</p>
                <p style="
                    color: #557363;
                    font-size: 0.85rem;
                    margin: 4px 0 0 0;
                ">Guarda los resultados de tu predicción para consultarlos posteriormente</p>
            </div>
            """, unsafe_allow_html=True)

            excel_individual = generar_excel(
                datos,
                resultados_individuales,
                "Predicción individual"
            )

            pdf_individual = generar_pdf(
                datos,
                resultados_individuales,
                "Informe de predicción individual"
            )

            col_excel, col_pdf = st.columns(2)

            with col_excel:
                st.download_button(
                    "📊 Descargar Excel",
                    data=excel_individual,
                    file_name="ArvejaAI_prediccion.xlsx",
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                    key="descargar_excel_individual",
                    use_container_width=True
                )

            with col_pdf:
                st.download_button(
                    "📄 Descargar PDF",
                    data=pdf_individual,
                    file_name="ArvejaAI_prediccion.pdf",
                    mime="application/pdf",
                    key="descargar_pdf_individual",
                    use_container_width=True
                )

        except Exception as error:
            st.error(
                f"No fue posible realizar la predicción: {error}"
            )


# =====================================================
# 9. COMPARACION DE ESCENARIOS
# =====================================================

with tab2:

    
    st.markdown("""
    <div style="
        background: linear-gradient(120deg, #174D35, #2E8B57);
        border-radius: 14px;
        padding: 22px 25px;
        margin-bottom: 20px;
    ">
        <p style="
            color: #FFFFFF;
            font-size: 1.6rem;
            font-weight: 700;
            margin: 0;
        ">📊 Comparación de escenarios agrícolas</p>
        <p style="
            color: #EAF4EC;
            font-size: 0.95rem;
            margin: 7px 0 0 0;
        ">Evalúa diferentes condiciones productivas y compara los rendimientos estimados para el cultivo de arveja.</p>
    </div>
    """, unsafe_allow_html=True)


    
    colA, colB = st.columns(2)

    with colA:
        st.markdown("""
        <div style="
            background-color: #EAF4EC;
            border-left: 5px solid #174D35;
            border-radius: 10px;
            padding: 12px 16px;
            margin-bottom: 12px;
        ">
            <p style="
                color: #174D35;
                font-size: 1.1rem;
                font-weight: 700;
                margin: 0;
            ">🟢 Escenario A</p>
            <p style="
                color: #557363;
                font-size: 0.85rem;
                margin: 4px 0 0 0;
            ">Primera combinación de características productivas</p>
        </div>
        """, unsafe_allow_html=True)

        datos_A = crear_formulario("A")

    with colB:
        st.markdown("""
        <div style="
            background-color: #EAF4EC;
            border-left: 5px solid #2E8B57;
            border-radius: 10px;
            padding: 12px 16px;
            margin-bottom: 12px;
        ">
            <p style="
                color: #174D35;
                font-size: 1.1rem;
                font-weight: 700;
                margin: 0;
            ">🌿 Escenario B</p>
            <p style="
                color: #557363;
                font-size: 0.85rem;
                margin: 4px 0 0 0;
            ">Segunda combinación de características productivas</p>
        </div>
        """, unsafe_allow_html=True)

        datos_B = crear_formulario("B")


    if st.button(
        "📊 Comparar escenarios",
        type="primary",
        key="boton_comparacion"
    ):

        try:
            pred_A = float(modelo.predict(datos_A)[0])
            pred_B = float(modelo.predict(datos_B)[0])

            diferencia = pred_B - pred_A

            
            # Resultados comparativos
            st.markdown("""
            <div style="
                background-color: #EAF4EC;
                border-left: 5px solid #2E8B57;
                border-radius: 10px;
                padding: 12px 18px;
                margin: 20px 0 12px 0;
            ">
                <p style="
                    color: #174D35;
                    font-size: 1.1rem;
                    font-weight: 700;
                    margin: 0;
                ">📊 Resultados comparativos</p>
                <p styl="
                    color: #557363;
                    font-size: 0.85rem;
                    margin: 4px 0 0 0;
                ">Resumen de los rendimientos estimados para cada escenario</p>
            </div>
            """, unsafe_allow_html=True)

            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric(
                    "🟢 Escenario A",
                    f"{pred_A:.2f} t/ha"
                )

            with col2:
                st.metric(
                    "🌿 Escenario B",
                    f"{pred_B:.2f} t/ha"
                )

            with col3:
                st.metric(
                    "↔️ Diferencia B - A",
                    f"{diferencia:+.2f} t/ha"
                )

            st.markdown("""
            <div style="
                background-color: #EAF4EC;
                border-left: 5px solid #2E8B57;
                border-radius: 10px;
                padding: 12px 18px;
                margin: 20px 0 12px 0;
            ">
                <p style="
                    color: #174D35;
                    font-size: 1.1rem;
                    font-weight: 700;
                    margin: 0;
                ">🌾 Producción equivalente</p>
                <p style="
                    color: #557363;
                    font-size: 0.85rem;
                    margin: 4px 0 0 0;
                ">Conversión del rendimiento estimado de toneladas a kilogramos por hectárea</p>
            </div>
            """, unsafe_allow_html=True)

            col_kg1, col_kg2 = st.columns(2)

            col_kg1.metric(
                "Producción escenario A",
                f"{pred_A * 1000:,.0f} kg/ha"
            )

            col_kg2.metric(
                "Producción escenario B",
                f"{pred_B * 1000:,.0f} kg/ha"
            )  

            # Comparación de características de los escenarios
            st.markdown("### 🔎 Características comparadas")

            tabla_caracteristicas = pd.DataFrame({
                "Variable": [
                    "Municipio",
                    "Vereda",
                    "Temporada",
                    "Variedad",
                    "Tipo de suelo",
                    "Mes de siembra"
                ],
                "Escenario A": [
                    datos_A["Municipio"].iloc[0],
                    datos_A["Vereda"].iloc[0],
                    datos_A["Temporada"].iloc[0],
                    datos_A["Variedad"].iloc[0],
                    datos_A["Tipo_suelo"].iloc[0],
                    datos_A["Mes_siembra"].iloc[0]
                ],
                "Escenario B": [
                    datos_B["Municipio"].iloc[0],
                    datos_B["Vereda"].iloc[0],
                    datos_B["Temporada"].iloc[0],
                    datos_B["Variedad"].iloc[0],
                    datos_B["Tipo_suelo"].iloc[0],
                    datos_B["Mes_siembra"].iloc[0]
                ]
            })

            nombres_meses = [
                "Enero", "Febrero", "Marzo", "Abril",
                "Mayo", "Junio", "Julio", "Agosto",
                "Septiembre", "Octubre", "Noviembre",
                "Diciembre"
            ]

            tabla_caracteristicas.loc[
                tabla_caracteristicas["Variable"] == "Mes de siembra",
                "Escenario A"
            ] = nombres_meses[
                int(datos_A["Mes_siembra"].iloc[0]) - 1
            ]

            tabla_caracteristicas.loc[
                tabla_caracteristicas["Variable"] == "Mes de siembra",
                "Escenario B"
            ] = nombres_meses[
                int(datos_B["Mes_siembra"].iloc[0]) - 1
            ]

            st.dataframe(
                tabla_caracteristicas,
                hide_index=True,
                use_container_width=True
            ) 

            # Identificar variables modificadas
            st.markdown("""
            <div style="
                background-color: #EAF4EC;
                border-left: 5px solid #2E8B57;
                border-radius: 10px;
                padding: 12px 18px;
                margin: 20px 0 12px 0;
            ">
                <p style="
                    color: #174D35;
                    font-size: 1.1rem;
                    font-weight: 700;
                    margin: 0;
                ">🔍 Análisis de los cambios</p>
                <p style="
                    color: #557363;
                    font-size: 0.85rem;
                    margin: 4px 0 0 0;
                ">Identificación de las características que cambiaron y las que permanecieron iguales</p>
            </div>
            """, unsafe_allow_html=True)

            variables_cambiadas = []
            variables_iguales = []

            for _, fila in tabla_caracteristicas.iterrows():

                variable = fila["Variable"]
                valor_A = fila["Escenario A"]
                valor_B = fila["Escenario B"]

                if valor_A != valor_B:
                    variables_cambiadas.append(variable)
                else:
                    variables_iguales.append(variable)

            col_cambios, col_iguales = st.columns(2)

            with col_cambios:
                st.markdown("**Variables modificadas**")

                if variables_cambiadas:
                    for variable in variables_cambiadas:
                        st.markdown(f"- 🔄 {variable}")
                else:
                    st.info("No se modificaron características.")

            with col_iguales:
                st.markdown("**Variables sin cambios**")

                if variables_iguales:
                    for variable in variables_iguales:
                        st.markdown(f"- ✓ {variable}")
                else:
                    st.info("Todas las características cambiaron.")
                    
            
            grafico = pd.DataFrame({
                "Escenario": ["Escenario A", "Escenario B"],
                "Rendimiento estimado (t/ha)": [
                    pred_A, pred_B
                ]
            })

            st.markdown("""
            <div style="
                background-color: #EAF4EC;
                border-left: 5px solid #2E8B57;
                border-radius: 10px;
                padding: 12px 18px;
                margin: 20px 0 12px 0;
            ">
                <p style="
                    color: #174D35;
                    font-size: 1.1rem;
                    font-weight: 700;
                    margin: 0;
                ">📈 Gráfico comparativo</p>
                <p style="
                    color: #557363;
                    font-size: 0.85rem;
                    margin: 4px 0 0 0;
                ">Visualización de los rendimientos estimados para ambos escenarios</p>
            </div>
            """, unsafe_allow_html=True)

            import plotly.express as px

            figura = px.bar(
                grafico,
                x="Escenario",
                y="Rendimiento estimado (t/ha)",
                color="Escenario",
                color_discrete_map={
                    "Escenario A": "#174D35",
                    "Escenario B": "#2E8B57"
                },
                text="Rendimiento estimado (t/ha)"
            )

            figura.update_traces(
                texttemplate="%{text:.2f} t/ha",
                textposition="outside",
                marker_line_width=0
            )

            figura.update_layout(
                plot_bgcolor="#FFFFFF",
                paper_bgcolor="#FFFFFF",
                font=dict(
                    family="Arial",
                    color="#174D35",
                    size=13
                ),
                yaxis=dict(
                    title="Rendimiento estimado (t/ha)",
                    rangemode="tozero",
                    showgrid=True,
                    gridcolor="#EAF4EC",
                    zeroline=False
                ),
                xaxis=dict(
                    title="",
                    showgrid=False
                ),
                showlegend=False,
                margin=dict(l=20, r=20, t=45, b=20),
                height=400
            )

            st.plotly_chart(
                figura,
                use_container_width=True
            )

            st.markdown("""
            <div style="
                background-color: #EAF4EC;
                border-left: 5px solid #2E8B57;
                border-radius: 10px;
                padding: 12px 18px;
                margin: 20px 0 12px 0;
            ">
                <p style="
                    color: #174D35;
                    font-size: 1.1rem;
                    font-weight: 700;
                    margin: 0;
                ">📊 Interpretación comparativa</p>
                <p style="
                    color: #557363;
                    font-size: 0.85rem;
                    margin: 4px 0 0 0;
                ">Análisis de las diferencias entre los rendimientos estimados</p>
            </div>
            """, unsafe_allow_html=True)

            if diferencia > 0:
                st.success(
                    f"El escenario B presenta un rendimiento "
                    f"estimado superior al escenario A por "
                    f"{abs(diferencia):.2f} t/ha "
                    f"({abs(diferencia) * 1000:,.0f} kg/ha)."
                )

            elif diferencia < 0:
                st.info(
                    f"El escenario A presenta un rendimiento "
                    f"estimado superior al escenario B por "
                    f"{abs(diferencia):.2f} t/ha "
                    f"({abs(diferencia) * 1000:,.0f} kg/ha)."
                )

            else:
                st.info(
                    "Los dos escenarios presentan el mismo "
                    "rendimiento estimado."
                )

            st.caption(
                "Esta diferencia corresponde exclusivamente "
                "a las estimaciones del modelo. No demuestra "
                "que las características modificadas sean "
                "la causa de la variación del rendimiento."
            )

            # Preparar los datos de ambos escenarios
            datos_comparacion = pd.concat([
                datos_A.assign(Escenario="A"),
                datos_B.assign(Escenario="B")
            ], ignore_index=True)

            resultados_comparacion = pd.DataFrame({
                "Escenario": ["A", "B"],
                "Rendimiento estimado (t/ha)": [
                    round(pred_A, 2),
                    round(pred_B, 2)
                ],
                "Producción equivalente (kg/ha)": [
                    round(pred_A * 1000, 0),
                    round(pred_B * 1000, 0)
                ],
                "Diferencia B - A (t/ha)": [
                    None,
                    round(diferencia, 2)
                ]
            })

            st.markdown("""
            <div style="
                background-color: #EAF4EC;
                border-left: 5px solid #2E8B57;
                border-radius: 10px;
                padding: 12px 18px;
                margin: 20px 0 12px 0;
            ">
                <p style="
                    color: #174D35;
                    font-size: 1.1rem;
                    font-weight: 700;
                    margin: 0;
                ">📥 Descargar informe comparativo</p>
                <p style="
                    color: #557363;
                    font-size: 0.85rem;
                    margin: 4px 0 0 0;
                ">Exporta los resultados y las características de ambos escenarios en formato Excel o PDF</p>
            </div>
            """, unsafe_allow_html=True)

            # Incorporar características al informe
            datos_caracteristicas = tabla_caracteristicas.copy()
            
            excel_comparacion = generar_excel(
                datos_comparacion,
                resultados_comparacion,
                "Comparación de escenarios",
                caracteristicas=datos_caracteristicas
            )

            pdf_comparacion = generar_pdf(
                datos_comparacion,
                resultados_comparacion,
                "Informe de comparación de escenarios"
            )

            col_excel, col_pdf = st.columns(2)

            with col_excel:
                st.download_button(
                    "📊 Descargar Excel",
                    data=excel_comparacion,
                    file_name="ArvejaAI_comparacion.xlsx",
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                    key="descargar_excel_comparacion"
                )

            with col_pdf:
                st.download_button(
                    "📄 Descargar PDF",
                    data=pdf_comparacion,
                    file_name="ArvejaAI_comparacion.pdf",
                    mime="application/pdf",
                    key="descargar_pdf_comparacion"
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

    st.markdown("""
    <div style="
        background: linear-gradient(120deg, #174D35, #2E8B57);
        border-radius: 14px;
        padding: 22px 25px;
        margin-bottom: 20px;
    ">
        <p style="
            color: #FFFFFF;
            font-size: 1.6rem;
            font-weight: 700;
            margin: 0;
        ">🌱 Acerca de ArvejaAI</p>
        <p style="
            color: #EAF4EC;
            font-size: 0.95rem;
            margin: 7px 0 0 0;
        ">Inteligencia artificial aplicada a la estimación del rendimiento del cultivo de arveja en Ipiales y Pupiales, Nariño.</p>
    </div>
    """, unsafe_allow_html=True)


    with st.expander("🔎 Diagnóstico de la base de datos"):

        st.markdown("""
        <div style="
            background-color: #EAF4EC;
            border-left: 5px solid #2E8B57;
            border-radius: 8px;
            padding: 10px 15px;
            margin-bottom: 15px;
        ">
            <p style="
                color: #174D35;
                font-size: 1.05rem;
                font-weight: 700;
                margin: 0;
            ">📋 Calidad de los datos</p>
        </div>
        """, unsafe_allow_html=True)

        if duplicados > 0:
            st.warning(
                f"Se encontraron {duplicados} registros duplicados."
            )
        else:
            st.success(
                "La base de datos no contiene registros duplicados."
            )

        if total_faltantes > 0:
            st.warning(
                f"Se encontraron {total_faltantes} datos faltantes."
            )
            st.dataframe(
                faltantes[faltantes > 0]
            )
        else:
            st.success(
                "La base de datos no contiene datos faltantes."
            )

        st.divider()

            
        st.markdown("""
    <div style="
        background-color: #F5F7F5;
        border: 1px solid #E0EAE2;
        border-radius: 12px;
        padding: 18px 20px;
        margin: 12px 0 22px 0;
    ">
        <p style="
            color: #174D35;
            font-size: 1.05rem;
            font-weight: 700;
            margin: 0 0 10px 0;
        ">🌱 ¿Qué es ArvejaAI?</p>
        <p style="color: #34443A; margin: 0;">
            ArvejaAI es un proyecto de inteligencia artificial aplicada a la
            agricultura, enfocado en la estimación del rendimiento del cultivo
            de arveja (<i>Pisum sativum L.</i>) en los municipios de Ipiales y
            Pupiales, departamento de Nariño, Colombia.
        </p>
        <p style="color: #34443A; margin: 10px 0 0 0;">
            La herramienta integra datos históricos de producción agrícola
            con técnicas de aprendizaje automático para identificar patrones
            relacionados con el rendimiento del cultivo y generar estimaciones
            que apoyen el análisis y la toma de decisiones agrícolas.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div style="
        background-color: #EAF4EC;
        border-left: 5px solid #2E8B57;
        border-radius: 8px;
        padding: 10px 15px;
        margin: 18px 0 12px 0;
    ">
        <p style="
            color: #174D35;
            font-size: 1.05rem;
            font-weight: 700;
            margin: 0;
        ">🎯 Objetivo del proyecto</p>
    </div>
    """, unsafe_allow_html=True)

    st.write("""
    Desarrollar una herramienta predictiva basada en datos históricos
    agrícolas que permita estimar el rendimiento del cultivo de arveja
    mediante técnicas de Machine Learning, considerando variables
    relacionadas con la ubicación geográfica, las características
    del cultivo y el establecimiento de la siembra.
    """)

    st.markdown("""
    <div style="
        background-color: #EAF4EC;
        border-left: 5px solid #2E8B57;
        border-radius: 8px;
        padding: 10px 15px;
        margin: 18px 0 12px 0;
    ">
        <p style="
            color: #174D35;
            font-size: 1.05rem;
            font-weight: 700;
            margin: 0;
        ">🤖 Modelo de Machine Learning</p>
    </div>
    """, unsafe_allow_html=True)

    st.info(
        "ArvejaAI utiliza Gradient Boosting Regressor, "
        "un algoritmo de aprendizaje automático basado "
        "en la combinación secuencial de árboles de decisión."
    )

    st.write("""
    **Algoritmo utilizado: Gradient Boosting Regressor.**

    Este algoritmo combina varios árboles de decisión que se construyen
    de manera secuencial. Cada nuevo árbol busca corregir los errores
    de los anteriores, mejorando progresivamente la capacidad del
    modelo para realizar estimaciones.

    El modelo fue entrenado con 120 registros históricos y utiliza
    seis variables predictoras.
    """)

    st.markdown("""
    <div style="
        background-color: #EAF4EC;
        border-left: 5px solid #2E8B57;
        border-radius: 8px;
        padding: 10px 15px;
        margin: 18px 0 12px 0;
    ">
        <p style="
            color: #174D35;
            font-size: 1.05rem;
            font-weight: 700;
            margin: 0;
        ">📊 Resultados de la validación del modelo</p>
    </div>
    """, unsafe_allow_html=True)

    
    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "📉 Error absoluto medio (MAE)",
            "0,4345 t/ha"
        )

    with col2:
        st.metric(
            "📈 Coeficiente de determinación (R²)",
            "0,6159"
        )

    st.caption(
        "Resultados obtenidos mediante validación cronológica "
        "con 24 registros de prueba."
    )

    st.markdown("""
    <div style="
        background-color: #EAF4EC;
        border-left: 5px solid #2E8B57;
        border-radius: 8px;
        padding: 10px 15px;
        margin: 18px 0 12px 0;
    ">
        <p style="
            color: #174D35;
            font-size: 1.05rem;
            font-weight: 700;
            margin: 0;
        ">⚠️ Limitaciones del modelo</p>
    </div>
    """, unsafe_allow_html=True)

    st.warning("""
    - Las estimaciones dependen de la calidad y representatividad
      de los registros históricos utilizados para entrenar el modelo.
    - El modelo utiliza seis variables predictoras y no contempla
      todos los factores que pueden influir en el rendimiento,
      como condiciones climáticas, manejo agronómico o incidencia
      de plagas y enfermedades.
    - Los resultados son estimaciones estadísticas y no garantizan
      el rendimiento que se obtendrá en campo.
    - Su desempeño puede variar cuando se utiliza en condiciones
      diferentes a las representadas en los datos de entrenamiento.
    """)

    st.caption(
        "ArvejaAI es una herramienta de apoyo para el análisis "
        "agrícola y no sustituye la evaluación técnica en campo."
    )

    st.markdown("""
    <div style="
        background-color: #EAF4EC;
        border-left: 5px solid #2E8B57;
        border-radius: 8px;
        padding: 10px 15px;
        margin: 18px 0 12px 0;
    ">
        <p style="
            color: #174D35;
            font-size: 1.05rem;
            font-weight: 700;
            margin: 0;
        ">📋 Variables predictoras del modelo</p>
    </div>
    """, unsafe_allow_html=True)

    st.write("""
    El modelo utiliza seis variables de entrada que describen
    características geográficas y productivas del cultivo.
    Estas permiten identificar patrones presentes en los
    registros históricos y utilizarlos para estimar el rendimiento.
    """)

    st.markdown("""
    <div style="
        background-color: #EAF4EC;
        border-left: 5px solid #2E8B57;
        border-radius: 8px;
        padding: 10px 15px;
        margin: 18px 0 12px 0;
    ">
        <p style="
            color: #174D35;
            font-size: 1.05rem;
            font-weight: 700;
            margin: 0;
        ">📊 Resumen de la base de datos</p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("📋 Registros", "120")

    with col2:
        st.metric("🔢 Variables", "26")

    with col3:
        st.metric("📍 Municipios", "2")
        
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
            "Periodo agrícola registrado (Primera, Segunda o Intermedia).",
            "Material vegetal de arveja cultivado.",
            "Clasificación del suelo donde se establece el cultivo.",
            "Mes en el que se realiza la siembra."
        ]
    })

    st.dataframe(
        variables,
        use_container_width=True,
        hide_index=True
    )

    st.markdown("""
    <div style="
        background-color: #EAF4EC;
        border-left: 5px solid #2E8B57;
        border-radius: 8px;
        padding: 10px 15px;
        margin: 18px 0 12px 0;
    ">
        <p style="
            color: #174D35;
            font-size: 1.05rem;
            font-weight: 700;
            margin: 0;
        ">📈 Variable estimada por ArvejaAI</p>
    </div>
    """, unsafe_allow_html=True)

    st.info("""
    **Rendimiento del cultivo de arveja, expresado en toneladas
    por hectárea (t/ha).**

    Representa la cantidad de arveja producida en relación con
    una hectárea de superficie cultivada. El modelo utiliza las
    características ingresadas para generar una estimación del
    rendimiento y facilitar la comparación de escenarios productivos.
    """)

    st.markdown("""
    <div style="
        background-color: #EAF4EC;
        border-left: 5px solid #2E8B57;
        border-radius: 8px;
        padding: 10px 15px;
        margin: 18px 0 12px 0;
    ">
        <p style="
            color: #174D35;
            font-size: 1.05rem;
            font-weight: 700;
            margin: 0;
        ">⚠️ Consideraciones de uso</p>
    </div>
    """, unsafe_allow_html=True)

    st.warning("""
    - Las predicciones se generan a partir de patrones identificados
      en los registros históricos utilizados para entrenar el modelo.
    - Los resultados son estimaciones y no garantizan el rendimiento
      real del cultivo.
    - La calidad de las predicciones depende de la cantidad,
      calidad y representatividad de los datos disponibles.
    - El modelo no incorpora directamente todos los factores que
      pueden afectar la producción, como el clima, el manejo
      agronómico, la fertilización y la incidencia de plagas
      y enfermedades.
    - Las estimaciones deben utilizarse como información de apoyo
      y no como sustituto de la evaluación técnica en campo.
    - La aplicación está orientada a los registros de Ipiales y
      Pupiales. Su utilización en otras zonas requiere validación
      adicional.
    """)


    # =====================================================
    # ANALISIS DE INTERPRETABILIDAD DEL MODELO - SHAP
    # =====================================================

    st.divider()

    st.markdown("""
    <div style="
        background: linear-gradient(120deg, #174D35, #2E8B57);
        padding: 18px 24px;
        border-radius: 12px;
        margin-bottom: 20px;
    ">
        <h3 style="
            color: #FFFFFF;
            margin: 0;
            font-size: 1.25rem;
        ">
            🔬 Interpretabilidad del modelo
        </h3>
        <p style="
            color: #E5F2E8;
            margin: 6px 0 0 0;
            font-size: 0.9rem;
        ">
            Análisis SHAP de las variables predictoras
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div style="
        background-color: #EAF4EC;
        border-left: 5px solid #2E8B57;
        padding: 16px 20px;
        border-radius: 10px;
        margin-bottom: 22px;
    ">
        <p style="
            color: #26372D;
            font-size: 0.95rem;
            margin: 0;
            line-height: 1.6;
        ">
            El análisis SHAP (SHapley Additive exPlanations)
            permite interpretar cómo contribuyen las variables
            predictoras a las estimaciones realizadas por el modelo.
            Sus resultados permiten identificar cuáles tuvieron
            mayor influencia en las predicciones del conjunto evaluado.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div style="
        background-color: #EAF4EC;
        border-left: 4px solid #2E8B57;
        padding: 11px 16px;
        border-radius: 9px;
        margin: 18px 0 12px 0;
    ">
        <h4 style="
            color: #174D35;
            margin: 0;
            font-size: 1rem;
        ">
            📊 Importancia de las variables predictoras
        </h4>
    </div>
    """, unsafe_allow_html=True)

    importancia_shap = pd.DataFrame({
        "Variable": [
            "Mes de siembra",
            "Tipo de suelo",
            "Temporada",
            "Variedad",
            "Vereda",
            "Municipio"
        ],
        "Importancia SHAP": [
            0.291357,
            0.251335,
            0.131872,
            0.095067,
            0.033305,
            0.000000
        ]
    })

    importancia_shap = importancia_shap.sort_values(
        "Importancia SHAP",
        ascending=False
    )

    grafico_shap = px.bar(
        importancia_shap.sort_values(
            "Importancia SHAP",
            ascending=True
        ),
        x="Importancia SHAP",
        y="Variable",
        orientation="h",
        text="Importancia SHAP",
        color_discrete_sequence=["#2E8B57"],
        title="Importancia global de las variables"
    )

    grafico_shap.update_traces(
        texttemplate="%{text:.3f}",
        textposition="outside",
        cliponaxis=False
    )

    grafico_shap.update_layout(
        plot_bgcolor="#FFFFFF",
        paper_bgcolor="#FFFFFF",
        font=dict(color="#26372D"),
        title_font=dict(size=17, color="#174D35"),
        xaxis_title="Importancia SHAP promedio",
        yaxis_title="",
        xaxis=dict(
            showgrid=True,
            gridcolor="#EAF4EC",
            zeroline=False
        ),
        yaxis=dict(showgrid=False),
        margin=dict(l=10, r=55, t=55, b=40),
        height=400
    )

    st.plotly_chart(
        grafico_shap,
        use_container_width=True
    )

    st.dataframe(
        importancia_shap.sort_values(
            "Importancia SHAP",
            ascending=False
        ).reset_index(drop=True),
        use_container_width=True,
        hide_index=True
    )

    st.markdown("""
    <div style="
        background-color: #FFFFFF;
        border: 1px solid #DCE8DE;
        border-radius: 12px;
        padding: 18px 22px;
        margin: 20px 0;
        box-shadow: 0 2px 7px rgba(23, 77, 53, 0.05);
    ">
        <h4 style="color: #174D35; margin-top: 0;">
            🧭 Interpretación de los resultados
        </h4>
        <p style="color: #26372D; line-height: 1.7;">
            <b>Mes de siembra:</b> fue la variable con mayor importancia
            SHAP en el conjunto evaluado.
        </p>
        <p style="color: #26372D; line-height: 1.7;">
            <b>Tipo de suelo:</b> ocupó el segundo lugar, mostrando
            una contribución importante en las estimaciones.
        </p>
        <p style="color: #26372D; line-height: 1.7;">
            <b>Temporada:</b> presentó una influencia intermedia.
        </p>
        <p style="color: #26372D; line-height: 1.7;">
            <b>Variedad:</b> también contribuyó a las predicciones,
            aunque en menor magnitud.
        </p>
        <p style="color: #26372D; line-height: 1.7;">
            <b>Vereda:</b> presentó una contribución más reducida.
        </p>
        <p style="color: #26372D; line-height: 1.7; margin-bottom: 0;">
            <b>Municipio:</b> no presentó contribuciones SHAP distintas
            de cero en este análisis.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div style="background-color: #EAF4EC; border-left: 4px solid #2E8B57; padding: 11px 16px; border-radius: 9px; margin: 18px 0 12px 0;">
        <h4 style="color: #174D35; margin: 0; font-size: 1rem;">
            📅 Influencia del mes de siembra
        </h4>
    </div>
    """, unsafe_allow_html=True)

    influencia_mes = pd.DataFrame({
        "Mes": [
            "Enero", "Febrero", "Marzo", "Agosto", "Octubre"
        ],
        "Registros": [1, 1, 2, 10, 10],
        "SHAP promedio": [
            0.193702,
            0.190969,
            0.155306,
            0.170769,
            -0.458961
        ]
    })

    grafico_mes_shap = px.bar(
        influencia_mes.sort_values(
            "SHAP promedio",
            ascending=True
        ),
        x="SHAP promedio",
        y="Mes",
        orientation="h",
        text="SHAP promedio",
        color="SHAP promedio",
        color_continuous_scale=[
            [0, "#C65D5D"],
            [0.5, "#F5F7F5"],
            [1, "#2E8B57"]
        ],
        title="Contribución SHAP según el mes de siembra"
    )

    grafico_mes_shap.update_traces(
        texttemplate="%{text:.3f}",
        textposition="outside",
        cliponaxis=False
    )

    grafico_mes_shap.update_layout(
        plot_bgcolor="#FFFFFF",
        paper_bgcolor="#FFFFFF",
        font=dict(color="#26372D"),
        title_font=dict(size=17, color="#174D35"),
        xaxis_title="Valor SHAP promedio",
        yaxis_title="",
        xaxis=dict(
            zeroline=True,
            zerolinecolor="#174D35",
            zerolinewidth=2,
            showgrid=True,
            gridcolor="#EAF4EC"
        ),
        yaxis=dict(showgrid=False),
        coloraxis_showscale=False,
        margin=dict(l=10, r=55, t=55, b=40),
        height=350
    )

    st.plotly_chart(
        grafico_mes_shap,
        use_container_width=True
    )

    st.dataframe(
        influencia_mes,
        use_container_width=True,
        hide_index=True
    )

    st.markdown("""
    <div style="background-color: #EAF4EC; border-left: 4px solid #2E8B57; padding: 11px 16px; border-radius: 9px; margin: 18px 0 12px 0;">
        <h4 style="color: #174D35; margin: 0; font-size: 1rem;">
            🌱 Influencia del tipo de suelo
        </h4>
    </div>
    """, unsafe_allow_html=True)

    influencia_suelo = pd.DataFrame({
        "Tipo de suelo": [
            "Franco",
            "Orgánico",
            "Franco arcilloso",
            "Franco arenoso",
            "Arcilloso"
        ],
        "Registros": [5, 5, 3, 4, 7],
        "SHAP promedio": [
            0.103061,
            0.030665,
            0.000000,
            -0.001588,
            -0.513952
        ]
    })

    grafico_suelo_shap = px.bar(
        influencia_suelo.sort_values(
            "SHAP promedio",
            ascending=True
        ),
        x="SHAP promedio",
        y="Tipo de suelo",
        orientation="h",
        text="SHAP promedio",
        color="SHAP promedio",
        color_continuous_scale=[
            [0, "#C65D5D"],
            [0.5, "#F5F7F5"],
            [1, "#2E8B57"]
        ],
        title="Contribución SHAP según el tipo de suelo"
    )

    grafico_suelo_shap.update_traces(
        texttemplate="%{text:.3f}",
        textposition="outside",
        cliponaxis=False
    )

    grafico_suelo_shap.update_layout(
        plot_bgcolor="#FFFFFF",
        paper_bgcolor="#FFFFFF",
        font=dict(color="#26372D"),
        title_font=dict(size=17, color="#174D35"),
        xaxis_title="Valor SHAP promedio",
        yaxis_title="",
        xaxis=dict(
            zeroline=True,
            zerolinecolor="#174D35",
            zerolinewidth=2,
            showgrid=True,
            gridcolor="#EAF4EC"
        ),
        yaxis=dict(showgrid=False),
        coloraxis_showscale=False,
        margin=dict(l=10, r=55, t=55, b=40),
        height=350
    )

    st.plotly_chart(
        grafico_suelo_shap,
        use_container_width=True
    )

    st.dataframe(
        influencia_suelo,
        use_container_width=True,
        hide_index=True
    )

    st.markdown("""
    <div style="background-color: #EAF4EC; border-left: 4px solid #2E8B57; padding: 11px 16px; border-radius: 9px; margin: 18px 0 12px 0;">
        <h4 style="color: #174D35; margin: 0; font-size: 1rem;">
            🌿 Influencia de la variedad
        </h4>
    </div>
    """, unsafe_allow_html=True)

    influencia_variedad = pd.DataFrame({
        "Variedad": [
            "Obonuco Andina",
            "Andina",
            "San Isidro",
            "Santa Isabel",
            "Alcalá",
            "ICA-Tominé"
        ],
        "Registros": [2, 3, 3, 7, 4, 5],
        "SHAP promedio": [
            0.264689,
            0.000000,
            0.000000,
            -0.004847,
            -0.135387,
            -0.136461
        ]
    })

    grafico_variedad_shap = px.bar(
        influencia_variedad.sort_values(
            "SHAP promedio",
            ascending=True
        ),
        x="SHAP promedio",
        y="Variedad",
        orientation="h",
        text="SHAP promedio",
        color="SHAP promedio",
        color_continuous_scale=[
            [0, "#C65D5D"],
            [0.5, "#F5F7F5"],
            [1, "#2E8B57"]
        ],
        title="Contribución SHAP según la variedad"
    )

    grafico_variedad_shap.update_traces(
        texttemplate="%{text:.3f}",
        textposition="outside",
        cliponaxis=False
    )

    grafico_variedad_shap.update_layout(
        plot_bgcolor="#FFFFFF",
        paper_bgcolor="#FFFFFF",
        font=dict(color="#26372D"),
        title_font=dict(size=17, color="#174D35"),
        xaxis_title="Valor SHAP promedio",
        yaxis_title="",
        xaxis=dict(
            zeroline=True,
            zerolinecolor="#174D35",
            zerolinewidth=2,
            showgrid=True,
            gridcolor="#EAF4EC"
        ),
        yaxis=dict(showgrid=False),
        coloraxis_showscale=False,
        margin=dict(l=10, r=55, t=55, b=40),
        height=380
    )

    st.plotly_chart(
        grafico_variedad_shap,
        use_container_width=True
    )

    st.dataframe(
        influencia_variedad,
        use_container_width=True,
        hide_index=True
    )

    st.markdown("""
    <div style="background-color: #EAF4EC; border-left: 4px solid #2E8B57; padding: 11px 16px; border-radius: 9px; margin: 18px 0 12px 0;">
        <h4 style="color: #174D35; margin: 0; font-size: 1rem;">
            📆 Influencia de la temporada
        </h4>
    </div>
    """, unsafe_allow_html=True)

    influencia_temporada = pd.DataFrame({
        "Temporada": [
            "Intermedia",
            "Primera",
            "Segunda"
        ],
        "Registros": [12, 2, 10],
        "SHAP promedio": [
            -0.190740,
            0.000000,
            0.000000
        ]
    })

    grafico_temporada_shap = px.bar(
        influencia_temporada.sort_values(
            "SHAP promedio",
            ascending=True
        ),
        x="SHAP promedio",
        y="Temporada",
        orientation="h",
        text="SHAP promedio",
        color="SHAP promedio",
        color_continuous_scale=[
            [0, "#C65D5D"],
            [0.5, "#F5F7F5"],
            [1, "#2E8B57"]
        ],
        title="Contribución SHAP según la temporada"
    )

    grafico_temporada_shap.update_traces(
        texttemplate="%{text:.3f}",
        textposition="outside",
        cliponaxis=False
    )

    grafico_temporada_shap.update_layout(
        plot_bgcolor="#FFFFFF",
        paper_bgcolor="#FFFFFF",
        font=dict(color="#26372D"),
        title_font=dict(size=17, color="#174D35"),
        xaxis_title="Valor SHAP promedio",
        yaxis_title="",
        xaxis=dict(
            zeroline=True,
            zerolinecolor="#174D35",
            zerolinewidth=2,
            showgrid=True,
            gridcolor="#EAF4EC"
        ),
        yaxis=dict(showgrid=False),
        coloraxis_showscale=False,
        margin=dict(l=10, r=55, t=55, b=40),
        height=320
    )

    st.plotly_chart(
        grafico_temporada_shap,
        use_container_width=True
    )

    st.dataframe(
        influencia_temporada,
        use_container_width=True,
        hide_index=True
    )

    st.markdown("""
    <div style="
        background-color: #FFF8E8;
        border-left: 5px solid #D69E36;
        border-radius: 10px;
        padding: 16px 20px;
        margin: 22px 0 15px 0;
    ">
        <h4 style="color: #805B16; margin-top: 0;">
            ⚠️ Consideraciones metodológicas
        </h4>
        <p style="color: #4A4030; line-height: 1.6;">
            El análisis SHAP se calculó sobre el modelo de validación,
            entrenado con 96 registros y evaluado con 24 registros
            de prueba mediante una división cronológica.
        </p>
        <p style="color: #4A4030; line-height: 1.6;">
            Estos resultados no corresponden directamente al modelo
            final de la aplicación, que fue entrenado con los 120
            registros disponibles.
        </p>
        <p style="color: #4A4030; line-height: 1.6;">
            Los valores SHAP representan contribuciones del modelo
            a sus predicciones; no demuestran relaciones causales
            ni permiten afirmar que una característica produzca
            por sí misma un aumento o disminución del rendimiento.
        </p>
        <p style="color: #4A4030; line-height: 1.6; margin-bottom: 0;">
            Algunas categorías tienen pocos registros en el conjunto
            de prueba. Por ello, sus resultados deben interpretarse
            con precaución y no como recomendaciones agronómicas
            definitivas.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div style="
        background-color: #F5F7F5;
        border: 1px solid #DCE8DE;
        border-radius: 8px;
        padding: 10px 15px;
        margin-top: 12px;
    ">
        <p style="
            color: #587060;
            font-size: 0.82rem;
            margin: 0;
        ">
            📚 <b>Fuente:</b> análisis SHAP de ArvejaAI.
            Resultados calculados sobre el conjunto de validación.
        </p>
    </div>
    """, unsafe_allow_html=True)


# =====================================================
# HISTORIAL DE PREDICCIONES
# =====================================================


with tab4:

    st.markdown("""
    <div style="
        background: linear-gradient(120deg, #174D35, #2E8B57);
        padding: 18px 24px;
        border-radius: 12px;
        margin-bottom: 18px;
    ">
        <h3 style="
            color: #FFFFFF;
            margin: 0;
            font-size: 1.25rem;
        ">
            📚 Historial de predicciones
        </h3>
        <p style="
            color: #E5F2E8;
            margin: 6px 0 0 0;
            font-size: 0.9rem;
        ">
            Seguimiento de las estimaciones realizadas en ArvejaAI
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div style="
        background-color: #EAF4EC;
        border-left: 5px solid #2E8B57;
        padding: 14px 18px;
        border-radius: 10px;
        margin-bottom: 20px;
    ">
        <p style="
            color: #26372D;
            margin: 0;
            font-size: 0.92rem;
        ">
            Consulta y descarga las predicciones individuales
            realizadas durante la sesión actual de ArvejaAI.
        </p>
    </div>
    """, unsafe_allow_html=True)

    if st.session_state.historial_predicciones:

        st.markdown(f"""
        <div style="
            background-color: #FFFFFF;
            border: 1px solid #DCE8DE;
            border-left: 5px solid #2E8B57;
            border-radius: 12px;
            padding: 16px 20px;
            margin: 15px 0 22px 0;
            box-shadow: 0 2px 7px rgba(23, 77, 53, 0.05);
        ">
            <p style="
                color: #587060;
                font-size: 0.9rem;
                font-weight: 600;
                margin: 0;
            ">
                📊 Total de predicciones realizadas
            </p>
            <p style="
                color: #174D35;
                font-size: 2rem;
                font-weight: 700;
                margin: 5px 0 0 0;
            ">
                {len(st.session_state.historial_predicciones)}
            </p>
        </div>
        """, unsafe_allow_html=True)

        historial = pd.concat(
            st.session_state.historial_predicciones,
            ignore_index=True
        )

        st.markdown("""
        <div style="
            background-color: #EAF4EC;
            border-left: 5px solid #2E8B57;
            border-radius: 10px;
            padding: 12px 18px;
            margin: 20px 0 12px 0;
        ">
            <p style="
                color: #174D35;
                font-size: 1.1rem;
                font-weight: 700;
                margin: 0;
            ">📈 Evolución de las predicciones</p>
            <p style="
                color: #557363;
                font-size: 0.85rem;
                margin: 4px 0 0 0;
            ">Rendimiento estimado en cada predicción realizada durante la sesión</p>
        </div>
        """, unsafe_allow_html=True)

        historial_grafico = historial.copy()
        historial_grafico["N.º de predicción"] = range(
            1, len(historial_grafico) + 1
        )

        figura_historial = px.line(
            historial_grafico,
            x="N.º de predicción",
            y="Rendimiento estimado (t/ha)",
            markers=True,
            text="Rendimiento estimado (t/ha)"
        )

        figura_historial.update_traces(
            line=dict(color="#2E8B57", width=3),
            marker=dict(color="#174D35", size=9),
            texttemplate="%{text:.2f}",
            textposition="top center"
        )

        figura_historial.update_layout(
            plot_bgcolor="#FFFFFF",
            paper_bgcolor="#FFFFFF",
            font=dict(
                family="Arial",
                color="#174D35",
                size=13
            ),
            xaxis_title="Número de predicción",
            yaxis_title="Rendimiento estimado (t/ha)",
            yaxis=dict(
                rangemode="tozero",
                gridcolor="#EAF4EC"
            ),
            xaxis=dict(
                showgrid=False
            ),
            showlegend=False,
            margin=dict(l=20, r=20, t=35, b=20),
            height=400
        )

        st.plotly_chart(
            figura_historial,
            use_container_width=True
        )

        st.markdown("""
        <div style="
            background-color: #EAF4EC;
            border-left: 4px solid #2E8B57;
            padding: 11px 16px;
            border-radius: 9px;
            margin: 18px 0 12px 0;
        ">
            <h4 style="
                color: #174D35;
                margin: 0;
                font-size: 1rem;
            ">
                📋 Registro de predicciones
            </h4>
        </div>
        """, unsafe_allow_html=True)
        
        st.dataframe(
            historial,
            use_container_width=True,
            hide_index=True
        )

        st.markdown("""
        <div style="
            background-color: #EAF4EC;
            border-left: 4px solid #2E8B57;
            padding: 11px 16px;
            border-radius: 9px;
            margin: 20px 0 12px 0;
        ">
            <h4 style="
                color: #174D35;
                margin: 0;
                font-size: 1rem;
            ">
                📥 Descargar historial
            </h4>
        </div>
        """, unsafe_allow_html=True) 

        archivo_excel = generar_excel(
            historial,
            pd.DataFrame({
                "Total de predicciones": [len(historial)]
            }),
            "Historial de predicciones"
        )

        col1, col2 = st.columns(2)

        with col1:
            st.download_button(
                "📊 Descargar historial Excel",
                data=archivo_excel,
                file_name="ArvejaAI_historial.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                key="descargar_historial"
            )

        with col2:
            if st.button(
                "🗑️ Limpiar historial",
                key="limpiar_historial"
            ):
                st.session_state.historial_predicciones = []
                st.rerun()

    else:
        st.markdown("""
        <div style="
            background-color: #EAF4EC;
            border: 1px solid #DCE8DE;
            border-left: 5px solid #2E8B57;
            border-radius: 12px;
            padding: 18px 20px;
            margin: 20px 0;
        ">
            <p style="
                color: #174D35;
                font-size: 1rem;
                font-weight: 700;
                margin: 0 0 6px 0;
            ">
                📋 Historial vacío
            </p>
            <p style="
                color: #26372D;
                font-size: 0.92rem;
                margin: 0;
            ">
                Todavía no hay predicciones registradas.
                Realiza una predicción individual para comenzar.
            </p>
        </div>
        """, unsafe_allow_html=True)


# =====================================================
# 8. EXPLORADOR AGRÍCOLA
# =====================================================

with tab5:

    st.markdown("""
    <div style="
        background: linear-gradient(120deg, #174D35, #2E8B57);
        padding: 18px 24px;
        border-radius: 12px;
        margin-bottom: 18px;
    ">
        <h3 style="
            color: #FFFFFF;
            margin: 0;
            font-size: 1.25rem;
        ">
            🌱 Explorador agrícola
        </h3>
        <p style="
            color: #E5F2E8;
            margin: 6px 0 0 0;
            font-size: 0.9rem;
        ">
            Consulta y análisis de los registros productivos de arveja
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div style="
        background-color: #EAF4EC;
        border-left: 5px solid #2E8B57;
        padding: 14px 18px;
        border-radius: 10px;
        margin-bottom: 20px;
    ">
        <p style="
            color: #26372D;
            margin: 0;
            font-size: 0.92rem;
        ">
            Explora los registros de producción de arveja,
            consulta indicadores y compara las características
            productivas de los cultivos.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div style="
        background-color: #FFF8E8;
        border: 1px solid #F0DDAA;
        border-left: 5px solid #D69E36;
        border-radius: 10px;
        padding: 14px 18px;
        margin: 15px 0 22px 0;
    ">
        <p style="
            color: #795817;
            font-size: 0.95rem;
            font-weight: 700;
            margin: 0 0 6px 0;
        ">
            ⚠️ Consideración sobre los datos
        </p>
        <p style="
            color: #5F5135;
            font-size: 0.88rem;
            margin: 0;
        ">
            Los registros de esta base de datos fueron organizados
            a partir de información reportada sobre variedades y
            algunos datos históricos, y posteriormente adaptados
            para fines académicos y experimentales. No constituyen
            una muestra completa ni mediciones directas de todos
            los productores de la región.
        </p>
    </div>
    """, unsafe_allow_html=True)

    # Copia de la base de datos
    explorador = datos_historicos.copy()

    # Filtros
    st.markdown("""
    <div style="
        background-color: #EAF4EC;
        border-left: 4px solid #2E8B57;
        padding: 11px 16px;
        border-radius: 9px;
        margin: 20px 0 14px 0;
    ">
        <h4 style="
            color: #174D35;
            margin: 0;
            font-size: 1rem;
        ">
            🔎 Filtros de consulta
        </h4>
        <p style="
            color: #557363;
            font-size: 0.85rem;
            margin: 4px 0 0 0;
        ">
            Selecciona los criterios para consultar los registros agrícolas.
        </p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    with col1:
        municipios_filtro = st.multiselect(
            "Municipio",
            sorted(explorador["Municipio"].dropna().unique()),
            default=sorted(explorador["Municipio"].dropna().unique()),
            key="explorador_municipios"
        )

    with col2:
        variedades_filtro = st.multiselect(
            "Variedad",
            sorted(explorador["Variedad"].dropna().unique()),
            default=sorted(explorador["Variedad"].dropna().unique()),
            key="explorador_variedades"
        )

    with col3:
        suelos_filtro = st.multiselect(
            "Tipo de suelo",
            sorted(explorador["Tipo_suelo"].dropna().unique()),
            default=sorted(explorador["Tipo_suelo"].dropna().unique()),
            key="explorador_suelos"
        )

    # Aplicar filtros
    explorador = explorador[
        explorador["Municipio"].isin(municipios_filtro)
        & explorador["Variedad"].isin(variedades_filtro)
        & explorador["Tipo_suelo"].isin(suelos_filtro)
    ]

    # Indicadores generales
    st.markdown("""
    <div style="
        background-color: #EAF4EC;
        border-left: 4px solid #2E8B57;
        padding: 11px 16px;
        border-radius: 9px;
        margin: 20px 0 14px 0;
    ">
        <h4 style="
            color: #174D35;
            margin: 0;
            font-size: 1rem;
        ">
            📊 Indicadores de producción
        </h4>
        <p style="
            color: #557363;
            font-size: 0.85rem;
            margin: 4px 0 0 0;
        ">
            Resumen estadístico de los registros según los filtros seleccionados.
        </p>
    </div>
    """, unsafe_allow_html=True)

    if not explorador.empty:

        total_registros = len(explorador)

        rendimiento_promedio = explorador[
            "Rendimiento_t_ha"
        ].mean()

        rendimiento_maximo = explorador[
            "Rendimiento_t_ha"
        ].max()

        rendimiento_minimo = explorador[
            "Rendimiento_t_ha"
        ].min()

        
        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric(
                label="📋 Registros",
                value=f"{total_registros}"
            )

        with col2:
            st.metric(
                label="📊 Promedio",
                value=f"{rendimiento_promedio:.2f} t/ha"
            )

        with col3:
            st.metric(
                label="⬆️ Máximo",
                value=f"{rendimiento_maximo:.2f} t/ha"
            )

        with col4:
            st.metric(
                label="⬇️ Mínimo",
                value=f"{rendimiento_minimo:.2f} t/ha"
            )


        st.divider()
      
        # Gráficos comparativos en dos columnas

        col_grafico1, col_grafico2 = st.columns(2)

        
        # Rendimiento por municipio
        with col_grafico1:
            st.markdown("""
            <div style="
                background-color: #EAF4EC;
                border-left: 4px solid #2E8B57;
                padding: 10px 14px;
                border-radius: 9px;
                margin-bottom: 12px;
            ">
                <h4 style="
                    color: #174D35;
                    margin: 0;
                    font-size: 0.95rem;
                ">
                    📍 Rendimiento por municipio
                </h4>
            </div>
            """, unsafe_allow_html=True) 

            rendimiento_municipio = (
                explorador.groupby("Municipio")["Rendimiento_t_ha"]
                .mean()
                .sort_values(ascending=False)
            )

            grafico_municipio = rendimiento_municipio.reset_index()

            figura_municipio = px.bar(
                grafico_municipio,
                x="Municipio",
                y="Rendimiento_t_ha",
                text="Rendimiento_t_ha",
                color_discrete_sequence=["#174D35"]
            )

            figura_municipio.update_traces(
                texttemplate="%{text:.2f} t/ha",
                textposition="outside",
                marker_line_width=0
            )

            figura_municipio.update_layout(
                plot_bgcolor="#FFFFFF",
                paper_bgcolor="#FFFFFF",
                font=dict(
                    family="Arial",
                    color="#174D35",
                    size=12
                ),
                xaxis_title="Municipio",
                yaxis_title="Rendimiento promedio (t/ha)",
                yaxis=dict(
                    rangemode="tozero",
                    gridcolor="#EAF4EC"
                ),
                xaxis=dict(showgrid=False),
                showlegend=False,
                margin=dict(l=15, r=15, t=35, b=20),
                height=350
            )

            st.plotly_chart(
                figura_municipio,
                use_container_width=True
            )

        
        # Rendimiento por variedad
        with col_grafico2:
            st.markdown("""
            <div style="
                background-color: #EAF4EC;
                border-left: 4px solid #2E8B57;
                padding: 10px 14px;
                border-radius: 9px;
                margin-bottom: 12px;
            ">
                <h4 style="
                    color: #174D35;
                    margin: 0;
                    font-size: 0.95rem;
                ">
                    🌿 Rendimiento por variedad
                </h4>
            </div>
            """, unsafe_allow_html=True)

            rendimiento_variedad = (
                explorador.groupby("Variedad")["Rendimiento_t_ha"]
                .mean()
                .sort_values(ascending=False)
            )

            grafico_variedad = rendimiento_variedad.reset_index()

            figura_variedad = px.bar(
                grafico_variedad,
                x="Variedad",
                y="Rendimiento_t_ha",
                text="Rendimiento_t_ha",
                color_discrete_sequence=["#2E8B57"]
            )

            figura_variedad.update_traces(
                texttemplate="%{text:.2f} t/ha",
                textposition="outside",
                marker_line_width=0
            )

            figura_variedad.update_layout(
                plot_bgcolor="#FFFFFF",
                paper_bgcolor="#FFFFFF",
                font=dict(
                    family="Arial",
                    color="#174D35",
                    size=12
                ),
                xaxis_title="Variedad",
                yaxis_title="Rendimiento promedio (t/ha)",
                yaxis=dict(
                    rangemode="tozero",
                    gridcolor="#EAF4EC"
                ),
                xaxis=dict(
                    showgrid=False,
                    tickangle=-25
                ),
                showlegend=False,
                margin=dict(l=15, r=15, t=35, b=45),
                height=350
            )

            st.plotly_chart(
                figura_variedad,
                use_container_width=True
            )

        st.divider()

        col_grafico3, col_grafico4 = st.columns(2)

        
        # Rendimiento por tipo de suelo
        with col_grafico3:
            st.markdown("""
            <div style="
                background-color: #EAF4EC;
                border-left: 4px solid #2E8B57;
                padding: 10px 14px;
                border-radius: 9px;
                margin-bottom: 12px;
            ">
                <h4 style="
                    color: #174D35;
                    margin: 0;
                    font-size: 0.95rem;
                ">
                    🌎 Rendimiento por tipo de suelo
                </h4>
            </div>
            """, unsafe_allow_html=True)

            rendimiento_suelo = (
                explorador.groupby("Tipo_suelo")["Rendimiento_t_ha"]
                .mean()
                .sort_values(ascending=False)
            )

            grafico_suelo = rendimiento_suelo.reset_index()

            figura_suelo = px.bar(
                grafico_suelo,
                x="Tipo_suelo",
                y="Rendimiento_t_ha",
                text="Rendimiento_t_ha",
                color_discrete_sequence=["#397D5A"]
            )

            figura_suelo.update_traces(
                texttemplate="%{text:.2f} t/ha",
                textposition="outside",
                marker_line_width=0
            )

            figura_suelo.update_layout(
                plot_bgcolor="#FFFFFF",
                paper_bgcolor="#FFFFFF",
                font=dict(
                    family="Arial",
                    color="#174D35",
                    size=12
                ),
                xaxis_title="Tipo de suelo",
                yaxis_title="Rendimiento promedio (t/ha)",
                yaxis=dict(
                    rangemode="tozero",
                    gridcolor="#EAF4EC"
                ),
                xaxis=dict(
                    showgrid=False,
                    tickangle=-20
                ),
                showlegend=False,
                margin=dict(l=15, r=15, t=35, b=40),
                height=350
            )

            st.plotly_chart(
                figura_suelo,
                use_container_width=True
            )

        
        
        # Rendimiento por mes de siembra
        with col_grafico4:
            st.markdown("""
            <div style="
                background-color: #EAF4EC;
                border-left: 4px solid #2E8B57;
                padding: 10px 14px;
                border-radius: 9px;
                margin-bottom: 12px;
            ">
                <h4 style="
                    color: #174D35;
                    margin: 0;
                    font-size: 0.95rem;
                ">
                    📅 Rendimiento según mes de siembra
                </h4>
            </div>
            """, unsafe_allow_html=True)

            rendimiento_mes = (
                explorador.groupby("Mes_siembra")["Rendimiento_t_ha"]
                .mean()
                .sort_index()
            )

            nombres_meses = {
                1: "Enero", 2: "Febrero", 3: "Marzo",
                4: "Abril", 5: "Mayo", 6: "Junio",
                7: "Julio", 8: "Agosto", 9: "Septiembre",
                10: "Octubre", 11: "Noviembre", 12: "Diciembre"
            }

            rendimiento_mes.index = [
                nombres_meses.get(int(mes), str(mes))
                for mes in rendimiento_mes.index
            ]

            grafico_mes = rendimiento_mes.reset_index()
            grafico_mes.columns = [
                "Mes de siembra",
                "Rendimiento_t_ha"
            ]

            figura_mes = px.bar(
                grafico_mes,
                x="Mes de siembra",
                y="Rendimiento_t_ha",
                text="Rendimiento_t_ha",
                color_discrete_sequence=["#2E8B57"]
            )

            figura_mes.update_traces(
                texttemplate="%{text:.2f} t/ha",
                textposition="outside",
                marker_line_width=0
            )

            figura_mes.update_layout(
                plot_bgcolor="#FFFFFF",
                paper_bgcolor="#FFFFFF",
                font=dict(
                    family="Arial",
                    color="#174D35",
                    size=11
                ),
                xaxis_title="Mes de siembra",
                yaxis_title="Rendimiento promedio (t/ha)",
                yaxis=dict(
                    rangemode="tozero",
                    gridcolor="#EAF4EC"
                ),
                xaxis=dict(
                    showgrid=False,
                    tickangle=-35
                ),
                showlegend=False,
                margin=dict(l=15, r=15, t=35, b=65),
                height=350
            )

            st.plotly_chart(
                figura_mes,
                use_container_width=True
            )


        # Tabla de registros
        st.markdown("""
        <div style="
            background-color: #EAF4EC;
            border-left: 4px solid #2E8B57;
            padding: 11px 16px;
            border-radius: 9px;
            margin: 20px 0 12px 0;
        ">
            <h4 style="
                color: #174D35;
                margin: 0;
                font-size: 1rem;
            ">
                📋 Registros consultados
            </h4>
            <p style="
                color: #557363;
                font-size: 0.85rem;
                margin: 4px 0 0 0;
            ">
                Datos correspondientes a los filtros seleccionados.
            </p>
        </div>
        """, unsafe_allow_html=True)

        st.dataframe(
            explorador,
            use_container_width=True,
            hide_index=True,
            height=400
        )

        # Descargar datos filtrados
        st.markdown("""
        <div style="
            background-color: #EAF4EC;
            border-left: 4px solid #2E8B57;
            padding: 11px 16px;
            border-radius: 9px;
            margin: 20px 0 12px 0;
        ">
            <h4 style="
                color: #174D35;
                margin: 0;
                font-size: 1rem;
            ">
                📥 Descargar información
            </h4>
            <p style="
                color: #557363;
                font-size: 0.85rem;
                margin: 4px 0 0 0;
            ">
                Exporta los registros correspondientes a los filtros aplicados.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        archivo_explorador = generar_excel(
            explorador,
            pd.DataFrame({
                "Total de registros": [total_registros],
                "Rendimiento promedio (t/ha)": [
                    rendimiento_promedio
                ]
            }),
            "Explorador agrícola"
        )

        st.download_button(
            "📥 Descargar datos filtrados en Excel",
            data=archivo_explorador,
            file_name="ArvejaAI_explorador_agricola.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            key="descargar_explorador"
        )

    else:
        st.markdown("""
        <div style="
            background-color: #EAF4EC;
            border: 1px solid #DCE8DE;
            border-left: 5px solid #2E8B57;
            border-radius: 12px;
            padding: 18px 20px;
            margin: 20px 0;
        ">
            <p style="
                color: #174D35;
                font-size: 1rem;
                font-weight: 700;
                margin: 0 0 6px 0;
            ">
                🔎 Sin registros disponibles
            </p>
            <p style="
                color: #26372D;
                font-size: 0.92rem;
                margin: 0;
            ">
                No se encontraron registros con los filtros seleccionados.
                Modifica los filtros para consultar los datos.
            </p>
        </div>
        """, unsafe_allow_html=True)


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

