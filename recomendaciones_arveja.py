
# =====================================================
# BASE DE CONOCIMIENTO AGRONOMICO DE ARVEJA
# Proyecto ArvejaAI
# Municipios: Ipiales y Pupiales, Nariño
# =====================================================

BASE_CONOCIMIENTO = {

    # 1. VARIEDADES
    
"variedades": {

    "Alcalá": {
        "tipo": "Variedad mejorada",
        "descripcion": "Material de arveja incluido en las opciones del modelo ArvejaAI. Sus características agronómicas específicas deben verificarse mediante documentación varietal.",
        "habito_crecimiento": "Pendiente de verificación",
        "adaptacion": "Pendiente de documentación para Ipiales y Pupiales.",
        "ciclo": "Sin dato técnico verificado",
        "rendimiento": "Sin dato experimental verificado",
        "sanidad": "Sin información varietal verificada sobre resistencia o susceptibilidad.",
        "manejo": "Verificar la procedencia de la semilla, el hábito de crecimiento y su adaptación a las condiciones del lote.",
        "fuente": "Documentación técnica específica pendiente de verificación."
    },

    "Andina": {
        "tipo": "Variedad de arveja",
        "descripcion": "Material reportado en sistemas productivos de arveja del sur de Nariño. Se requiere confirmar su identidad varietal y correspondencia con Obonuco Andina.",
        "habito_crecimiento": "Pendiente de verificación",
        "adaptacion": "Reportada en sistemas productivos del sur de Nariño.",
        "ciclo": "Sin dato técnico verificado",
        "rendimiento": "Sin dato experimental verificado",
        "sanidad": "Sin información varietal verificada sobre resistencia o susceptibilidad.",
        "manejo": "Confirmar la identidad varietal antes de definir las prácticas de tutorado y manejo.",
        "fuente": "Estudio de producción y comercialización de arveja en el sur de Nariño; identidad varietal pendiente de confirmación."
    },

    "ICA-Tominé": {
        "tipo": "Variedad de arveja",
        "descripcion": "Material incluido en las opciones del modelo ArvejaAI. Se requiere documentación específica para establecer sus características agronómicas.",
        "habito_crecimiento": "Pendiente de verificación",
        "adaptacion": "Pendiente de documentación para el contexto de Nariño.",
        "ciclo": "Sin dato técnico verificado",
        "rendimiento": "Sin dato experimental verificado",
        "sanidad": "Sin información varietal verificada sobre resistencia o susceptibilidad.",
        "manejo": "Consultar las características técnicas del material y utilizar semilla de procedencia confiable.",
        "fuente": "Documentación técnica específica pendiente de verificación."
    },

    "Obonuco Andina": {
        "tipo": "Variedad mejorada",
        "descripcion": "Material de arveja asociado con los procesos de mejoramiento y evaluación de cultivares para la región andina de Nariño.",
        "habito_crecimiento": "Pendiente de confirmar en ficha técnica.",
        "adaptacion": "Consultar las condiciones agroclimáticas de evaluación y adaptación reportadas por la entidad desarrolladora.",
        "ciclo": "Sin dato técnico verificado",
        "rendimiento": "Sin dato experimental verificado",
        "sanidad": "Pendiente de documentación específica.",
        "manejo": "Utilizar semilla de calidad y verificar las recomendaciones de siembra, tutorado y manejo agronómico de la ficha técnica.",
        "fuente": "AGROSAVIA; ficha técnica específica pendiente de incorporación."
    },

    "San Isidro": {
        "tipo": "Variedad de arveja",
        "descripcion": "Nombre utilizado en el formulario de ArvejaAI para identificar el material San Isidro. Se debe confirmar si corresponde a Obonuco San Isidro.",
        "habito_crecimiento": "Pendiente de verificación",
        "adaptacion": "Pendiente de confirmar mediante documentación varietal.",
        "ciclo": "Sin dato técnico verificado",
        "rendimiento": "Sin dato experimental verificado",
        "sanidad": "Sin información varietal verificada sobre resistencia o susceptibilidad.",
        "manejo": "Confirmar la identidad de la semilla y consultar las recomendaciones técnicas correspondientes antes de establecer el cultivo.",
        "fuente": "AGROSAVIA; identidad varietal pendiente de confirmación."
    },

    "Santa Isabel": {
        "tipo": "Variedad de arveja",
        "descripcion": "Material incluido en las opciones del modelo ArvejaAI. Se requiere verificar su identificación y características agronómicas mediante documentación técnica.",
        "habito_crecimiento": "Pendiente de verificación",
        "adaptacion": "Sin información local verificada.",
        "ciclo": "Sin dato técnico verificado",
        "rendimiento": "Sin dato experimental verificado",
        "sanidad": "Sin información varietal verificada sobre resistencia o susceptibilidad.",
        "manejo": "Verificar el hábito de crecimiento, la calidad de la semilla y la necesidad de tutorado.",
        "fuente": "Documentación técnica específica pendiente de verificación."
    }

},

    

    # 2. SUELOS
    "suelos": {

        "Arcilloso": {
            "caracteristicas": "Presenta predominio de partículas finas, mayor retención de agua y drenaje potencialmente lento.",
            "manejo": "Verificar el drenaje, evitar el tránsito de maquinaria cuando el suelo esté demasiado húmedo y prevenir el encharcamiento."
        },

        "Franco": {
            "caracteristicas": "Presenta una proporción relativamente equilibrada de arena, limo y arcilla.",
            "manejo": "Conservar la materia orgánica, monitorear la humedad y mantener una adecuada estructura del suelo."
        },

        "Franco arcilloso": {
            "caracteristicas": "Contiene una proporción importante de arcilla, por lo que puede retener bastante humedad.",
            "manejo": "Revisar el drenaje y evitar labores de preparación cuando el suelo presente exceso de humedad."
        },

        "Franco arenoso": {
            "caracteristicas": "Presenta mayor proporción de arena y generalmente menor retención de agua que los suelos arcillosos.",
            "manejo": "Monitorear la humedad con mayor frecuencia y favorecer la incorporación de materia orgánica."
        },

        "Orgánico": {
            "caracteristicas": "Presenta un contenido elevado de materia orgánica, aunque sus propiedades pueden variar considerablemente.",
            "manejo": "Evaluar el drenaje, la estabilidad del suelo y la disponibilidad de nutrientes antes de definir el manejo nutricional."
        }
    },

    # 3. EPOCAS DE SIEMBRA
    "siembra": {

        "Enero": {"recomendacion": "Consultar la humedad del suelo y el comportamiento reciente de las lluvias antes de establecer el cultivo."},
        "Febrero": {"recomendacion": "Verificar la disponibilidad de agua y evitar la siembra en suelos saturados."},
        "Marzo": {"recomendacion": "Evaluar las condiciones de precipitación, drenaje y humedad del terreno."},
        "Abril": {"recomendacion": "Monitorear las lluvias y las condiciones de humedad para planificar las labores de siembra."},
        "Mayo": {"recomendacion": "Verificar la humedad del suelo y la disponibilidad de agua durante el establecimiento del cultivo."},
        "Junio": {"recomendacion": "Revisar las condiciones climáticas y la humedad del terreno antes de realizar la siembra."},
        "Julio": {"recomendacion": "Evaluar la disponibilidad de agua y las condiciones de temperatura durante la emergencia."},
        "Agosto": {"recomendacion": "Planificar la siembra considerando la humedad del suelo y el comportamiento de las lluvias."},
        "Septiembre": {"recomendacion": "Monitorear las condiciones de humedad y drenaje durante la germinación y emergencia."},
        "Octubre": {"recomendacion": "Verificar la distribución de las lluvias y evitar el establecimiento en terrenos encharcados."},
        "Noviembre": {"recomendacion": "Revisar las condiciones de humedad y drenaje antes de establecer el cultivo."},
        "Diciembre": {"recomendacion": "Considerar la variabilidad de las lluvias y planificar el establecimiento según la humedad disponible en el terreno."}
    },

    # 4. SANIDAD VEGETAL
    "sanidad_vegetal": {

        
"plagas": {

    "minador_de_hojas": {
        "nombre": "Minador de hojas",
        "nombre_cientifico": "Liriomyza spp.",
        "identificacion": "Larvas que se desarrollan dentro de las hojas y producen galerías visibles en el tejido foliar.",
        "danos": "Reducción del área fotosintética cuando la infestación es elevada.",
        "monitoreo": "Inspeccionar periódicamente las hojas, identificar galerías y observar la presencia de larvas.",
        "manejo": "Registrar la incidencia, retirar hojas muy afectadas cuando sea viable y conservar los enemigos naturales. Evaluar las medidas de control según el nivel de infestación.",
        "fuente": "AGROSAVIA. Información técnica sobre manejo integrado de plagas en arveja."
    },

    "trips": {
        "nombre": "Trips",
        "nombre_cientifico": "Frankliniella spp.",
        "identificacion": "Insectos pequeños que pueden encontrarse en flores, brotes y hojas jóvenes.",
        "danos": "Raspaduras, manchas y deformaciones en tejidos jóvenes y estructuras florales.",
        "monitoreo": "Revisar flores, brotes y hojas jóvenes. Registrar la presencia de insectos y los síntomas de daño.",
        "manejo": "Favorecer el monitoreo periódico y conservar los organismos benéficos. Evaluar las medidas de manejo de acuerdo con la incidencia observada.",
        "fuente": "Documentación técnica de manejo fitosanitario de arveja; identificación específica pendiente de confirmación."
    },

    "afidos": {
        "nombre": "Áfidos o pulgones",
        "nombre_cientifico": "Aphis spp. y Myzus spp.",
        "identificacion": "Insectos pequeños que suelen formar colonias en brotes y en el envés de las hojas.",
        "danos": "Succión de savia, debilitamiento de brotes y posible transmisión de virus.",
        "monitoreo": "Inspeccionar brotes y envés de las hojas. Observar colonias, presencia de hormigas y síntomas de deformación.",
        "manejo": "Conservar enemigos naturales, monitorear las colonias y evaluar medidas de manejo integrado según la incidencia.",
        "fuente": "Documentación técnica de manejo fitosanitario de arveja; especies presentes por confirmar."
    },

    "trozadores": {
        "nombre": "Gusanos trozadores",
        "nombre_cientifico": "Agrotis spp.",
        "identificacion": "Larvas que pueden permanecer en el suelo y alimentarse cerca de la base de las plantas.",
        "danos": "Corte de plántulas a nivel del suelo y pérdida de plantas durante el establecimiento.",
        "monitoreo": "Revisar las plántulas y la base de los tallos. Buscar plantas cortadas y larvas en el suelo cercano.",
        "manejo": "Monitorear el lote durante el establecimiento, controlar malezas hospederas y evaluar medidas de manejo integrado.",
        "fuente": "Manual técnico de producción de semilla de arveja en Nariño."
    }
},

        
"enfermedades": {

    "ascochyta": {
        "nombre": "Mancha de Ascochyta",
        "nombre_cientifico": "Complejo de Ascochyta spp.",
        "identificacion": "Se manifiesta mediante manchas necróticas en hojas, tallos y vainas. La apariencia puede variar según el agente causal.",
        "sintomas": "Lesiones de color pardo o café, que pueden presentar bordes definidos y pequeños puntos oscuros.",
        "condiciones_favorables": "La humedad elevada y la presencia de residuos vegetales infectados pueden favorecer el desarrollo y dispersión de la enfermedad.",
        "danos": "Puede ocasionar pérdida de tejido foliar, lesiones en tallos y deterioro de las vainas.",
        "monitoreo": "Inspeccionar hojas inferiores, tallos y vainas. Registrar la aparición, distribución y evolución de las lesiones.",
        "manejo": "Utilizar semilla de calidad, favorecer la ventilación del cultivo, realizar rotación de cultivos y manejar adecuadamente los residuos vegetales afectados.",
        "fuente": "Universidad de Nariño. Documentación técnica sobre enfermedades del cultivo de arveja."
    },

    "mildeo_velloso": {
        "nombre": "Mildeo velloso",
        "nombre_cientifico": "Peronospora viciae",
        "identificacion": "Puede presentar manchas amarillentas en la superficie de las hojas y crecimiento de aspecto algodonoso en el envés.",
        "sintomas": "Clorosis, manchas foliares y crecimiento de estructuras del patógeno en condiciones de humedad elevada.",
        "condiciones_favorables": "Humedad relativa elevada, follaje mojado durante periodos prolongados y temperaturas frescas.",
        "danos": "Puede reducir el área fotosintética y afectar el desarrollo de las plantas.",
        "monitoreo": "Revisar especialmente las hojas inferiores y el envés, buscando manchas amarillentas y crecimiento algodonoso.",
        "manejo": "Favorecer la ventilación del cultivo, evitar el exceso de humedad sobre el follaje y utilizar semilla de calidad.",
        "fuente": "Documentación fitopatológica sobre mildeo velloso en leguminosas; especie causal por confirmar."
    },

    "oidio": {
        "nombre": "Oídio o mildeo polvoso",
        "nombre_cientifico": "Erysiphe pisi",
        "identificacion": "Se reconoce por la aparición de un crecimiento superficial blanquecino y pulverulento sobre hojas y otros tejidos.",
        "sintomas": "Manchas blancas que pueden extenderse y cubrir parte de la superficie foliar.",
        "condiciones_favorables": "Condiciones de humedad relativa elevada, temperaturas moderadas y circulación de aire limitada pueden favorecer su desarrollo.",
        "danos": "Puede reducir la capacidad fotosintética y afectar el vigor de las plantas.",
        "monitoreo": "Inspeccionar hojas, tallos y vainas para identificar la aparición y expansión del crecimiento blanquecino.",
        "manejo": "Realizar inspecciones periódicas, favorecer la ventilación y evitar densidades de siembra excesivas.",
        "fuente": "Documentación fitopatológica sobre oídio en arveja; identificación específica por verificar."
    },

    "antracnosis": {
        "nombre": "Antracnosis",
        "nombre_cientifico": "Colletotrichum spp.",
        "identificacion": "Puede producir lesiones oscuras y hundidas en tallos, hojas y vainas.",
        "sintomas": "Manchas necróticas que pueden presentar bordes definidos y afectar diferentes órganos de la planta.",
        "condiciones_favorables": "La humedad elevada, las lluvias y la presencia de residuos vegetales infectados pueden favorecer la enfermedad.",
        "danos": "Puede ocasionar lesiones en vainas y deteriorar la calidad comercial de la cosecha.",
        "monitoreo": "Inspeccionar hojas, tallos y vainas, prestando atención a lesiones oscuras y hundidas.",
        "manejo": "Utilizar semilla sana, realizar rotación de cultivos, retirar residuos vegetales afectados y favorecer la ventilación.",
        "fuente": "Documentación fitopatológica sobre antracnosis en leguminosas; especie causal por confirmar."
        }
    },
    },

    # 5. MANEJO PRODUCTIVO
    "manejo_productivo": {

        "preparacion_suelo": {
            "recomendacion": "Preparar el terreno procurando conservar su estructura, evitar la compactación y garantizar condiciones adecuadas de drenaje."
        },

        "semilla": {
            "recomendacion": "Utilizar semillas de buena calidad, con identidad varietal conocida y procedencia confiable."
        },

        "tutorado": {
            "recomendacion": "Evaluar el hábito de crecimiento de la variedad y establecer un sistema de tutorado cuando sea necesario."
        },

        "nutricion": {
            "recomendacion": "Realizar el manejo nutricional considerando las características del suelo, los requerimientos del cultivo y su etapa de desarrollo."
        },

        "control_malezas": {
            "recomendacion": "Mantener un monitoreo de malezas y evitar la competencia durante las etapas iniciales de establecimiento y crecimiento."
        },

        "cosecha": {
            "recomendacion": "Realizar seguimiento al desarrollo de las vainas y definir el momento de cosecha de acuerdo con el destino comercial de la producción."
        },

        "registros": {
            "recomendacion": "Registrar fechas de siembra y cosecha, variedad, manejo realizado y producción obtenida."
        }
    },

    "sistemas_produccion": {

        "vaina_verde": {
            "nombre": "Producción de arveja para vaina verde",
            "objetivo": "Obtener vainas tiernas con buen llenado, tamaño, color y uniformidad comercial.",
            "monitoreo": [
                "Revisar el llenado de las vainas.",
                "Verificar la uniformidad y apariencia de las vainas.",
                "Realizar cosechas oportunas para evitar la sobremadurez.",
                "Registrar la cantidad de vainas cosechadas y su calidad."
            ]
        },

        "grano_seco": {
            "nombre": "Producción de arveja para grano seco",
            "objetivo": "Obtener granos maduros, sanos y uniformes, con condiciones adecuadas para el secado y almacenamiento.",
            "monitoreo": [
                "Observar el desarrollo y maduración de las vainas.",
                "Identificar el momento de madurez fisiológica.",
                "Verificar el secado y la humedad del grano antes del almacenamiento.",
                "Registrar el rendimiento de grano seco y las pérdidas durante la cosecha."
            ]
        }
    }
}
