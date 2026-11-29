# =====================================================
# BASE DE CONOCIMIENTO AGRONOMICO DE ARVEJA
# Proyecto ArvejaAI
# Municipios: Ipiales y Pupiales, Nariño
# =====================================================

BASE_CONOCIMIENTO = {

      "variedades": {

        "Santa Isabel": {
            "tipo": "Variedad regional",
            "descripcion": (
                "Material tradicional de amplia utilización en Colombia. "
                "Presenta crecimiento voluble."
            ),
            "manejo": (
                "Verificar la necesidad de tutorado y realizar seguimiento "
                "al desarrollo de la planta y formación de vainas."
            ),
            "fuente": "DANE (2015)"
        },

        "Obonuco San Isidro": {
            "tipo": "Variedad mejorada",
            "descripcion": (
                "Material desarrollado mediante procesos de mejoramiento "
                "genético para las condiciones productivas de Nariño."
            ),
            "manejo": (
                "Utilizar semilla de procedencia confiable, verificar su "
                "identidad varietal y realizar seguimiento fitosanitario."
            ),
            "fuente": "AGROSAVIA"
        },

        "Obonuco Andina": {
            "tipo": "Variedad mejorada",
            "descripcion": (
                "Variedad desarrollada para las condiciones de la región "
                "andina y reconocida por sus características comerciales."
            ),
            "manejo": (
                "Utilizar semilla de calidad y verificar las condiciones "
                "de adaptación del cultivo en el lote."
            ),
            "fuente": "AGROSAVIA"
        },

        "Sureña": {
            "tipo": "Variedad mejorada",
            "descripcion": (
                "Material mejorado utilizado en sistemas productivos "
                "de arveja del departamento de Nariño."
            ),
            "manejo": (
                "Verificar la procedencia de la semilla y realizar "
                "seguimiento al crecimiento y desarrollo del cultivo."
            ),
            "fuente": "Universidad de Nariño"
        },

        "Sindamanoy": {
            "tipo": "Variedad mejorada",
            "descripcion": (
                "Material mejorado de arveja utilizado en la región "
                "andina colombiana."
            ),
            "manejo": (
                "Considerar su hábito de crecimiento voluble y evaluar "
                "la necesidad de un sistema de tutorado."
            ),
            "fuente": "Universidad de Nariño"
        }

    },

        "suelos": {

        "Arcilloso": {
            "caracteristicas": (
                "Presenta predominio de partículas finas, "
                "mayor retención de agua y drenaje potencialmente lento."
            ),
            "manejo": (
                "Verificar el drenaje, evitar el tránsito de maquinaria "
                "cuando el suelo esté demasiado húmedo y prevenir "
                "el encharcamiento."
            )
        },

        "Franco": {
            "caracteristicas": (
                "Presenta una proporción relativamente equilibrada "
                "de arena, limo y arcilla."
            ),
            "manejo": (
                "Conservar la materia orgánica, monitorear la humedad "
                "y mantener una adecuada estructura del suelo."
            )
        },

        "Franco arcilloso": {
            "caracteristicas": (
                "Contiene una proporción importante de arcilla, "
                "por lo que puede retener bastante humedad."
            ),
            "manejo": (
                "Revisar el drenaje y evitar labores de preparación "
                "cuando el suelo presente exceso de humedad."
            )
        },

        "Franco arenoso": {
            "caracteristicas": (
                "Presenta mayor proporción de arena y generalmente "
                "menor retención de agua que los suelos arcillosos."
            ),
            "manejo": (
                "Monitorear la humedad con mayor frecuencia y "
                "favorecer la incorporación de materia orgánica."
            )
        },

        "siembra": {

        "Enero": {
            "recomendacion": (
                "Consultar las condiciones de humedad del suelo "
                "y el comportamiento reciente de las lluvias "
                "antes de establecer el cultivo."
            )
        },

        "Febrero": {
            "recomendacion": (
                "Verificar la disponibilidad de agua y evitar "
                "la siembra en suelos saturados."
            )
        },

        "Marzo": {
            "recomendacion": (
                "Evaluar las condiciones de precipitación, "
                "drenaje y humedad del terreno."
            )
        },

        "Abril": {
            "recomendacion": (
                "Monitorear las lluvias y las condiciones de "
                "humedad para planificar las labores de siembra."
            )
        },

        "Mayo": {
            "recomendacion": (
                "Verificar la humedad del suelo y la disponibilidad "
                "de agua durante el establecimiento del cultivo."
            )
        },

        "Junio": {
            "recomendacion": (
                "Revisar las condiciones climáticas y la humedad "
                "del terreno antes de realizar la siembra."
            )
        },

        "Julio": {
            "recomendacion": (
                "Evaluar la disponibilidad de agua y las condiciones "
                "de temperatura durante la emergencia."
            )
        },

        "Agosto": {
            "recomendacion": (
                "Planificar la siembra considerando la humedad "
                "del suelo y el comportamiento de las lluvias."
            )
        },

        "Septiembre": {
            "recomendacion": (
                "Monitorear las condiciones de humedad y drenaje "
                "durante la germinación y emergencia."
            )
        },

        "Octubre": {
            "recomendacion": (
                "Verificar la distribución de las lluvias y evitar "
                "el establecimiento en terrenos encharcados."
            )
        },

        "Noviembre": {
            "recomendacion": (
                "Revisar las condiciones de humedad y drenaje "
                "antes de establecer el cultivo."
            )
        },

        "Diciembre": {
            "recomendacion": (
                "Considerar la variabilidad de las lluvias y "
                "planificar el establecimiento según la humedad "
                "disponible en el terreno."
            )
        }

    },

        "sanidad_vegetal": {

        "plagas": {

            "minador_de_hojas": {
                "nombre": "Minador de hojas",
                "manejo": (
                    "Inspeccionar periódicamente las hojas para "
                    "identificar galerías y daños. Registrar la "
                    "incidencia y evaluar la necesidad de medidas "
                    "de manejo."
                )
            },

            "trips": {
                "nombre": "Trips",
                "manejo": (
                    "Revisar flores, brotes y hojas jóvenes. "
                    "Monitorear la presencia de insectos y los "
                    "síntomas de daño."
                )
            },

            "afidos": {
                "nombre": "Áfidos o pulgones",
                "manejo": (
                    "Inspeccionar brotes y envés de las hojas. "
                    "Observar la presencia de colonias y posibles "
                    "síntomas asociados a la transmisión de virus."
                )
            },

            "trozadores": {
                "nombre": "Gusanos trozadores",
                "manejo": (
                    "Revisar las plántulas y la base de los tallos "
                    "para identificar cortes y daños durante "
                    "el establecimiento."
                )
            }

        },

        "enfermedades": {

            "ascochyta": {
                "nombre": "Ascochyta",
                "manejo": (
                    "Utilizar semilla de calidad, favorecer la "
                    "ventilación del cultivo y monitorear manchas "
                    "en hojas, tallos y vainas."
                )
            },

            "mildeo_velloso": {
                "nombre": "Mildeo velloso",
                "manejo": (
                    "Evitar condiciones de humedad prolongada "
                    "sobre el follaje y realizar inspecciones "
                    "periódicas de las hojas."
                )
            },

            "oidio": {
                "nombre": "Oídio",
                "manejo": (
                    "Monitorear la aparición de crecimiento "
                    "blanquecino sobre las hojas y realizar "
                    "seguimiento a su evolución."
                )
            },

            "antracnosis": {
                "nombre": "Antracnosis",
                "manejo": (
                    "Utilizar semilla sana, retirar residuos "
                    "vegetales afectados y monitorear lesiones "
                    "en hojas, tallos y vainas."
                )
            }

        }

    },

        "manejo_productivo": {

        "preparacion_suelo": {
            "recomendacion": (
                "Preparar el terreno procurando conservar "
                "su estructura, evitar la compactación y "
                "garantizar condiciones adecuadas de drenaje."
            )
        },

        "semilla": {
            "recomendacion": (
                "Utilizar semillas de buena calidad, con "
                "identidad varietal conocida y procedencia confiable."
            )
        },

        "tutorado": {
            "recomendacion": (
                "Evaluar el hábito de crecimiento de la variedad "
                "y establecer un sistema de tutorado cuando "
                "sea necesario para favorecer el desarrollo "
                "y facilitar las labores del cultivo."
            )
        },

        "nutricion": {
            "recomendacion": (
                "Realizar el manejo nutricional considerando "
                "las características del suelo, los requerimientos "
                "del cultivo y su etapa de desarrollo."
            )
        },

        "control_malezas": {
            "recomendacion": (
                "Mantener un monitoreo de malezas y evitar "
                "la competencia durante las etapas iniciales "
                "de establecimiento y crecimiento."
            )
        },

        "cosecha": {
            "recomendacion": (
                "Realizar seguimiento al desarrollo de las vainas "
                "y definir el momento de cosecha de acuerdo "
                "con el destino comercial de la producción."
            )
        },

        "registros": {
            "recomendacion": (
                "Registrar fechas de siembra y cosecha, variedad, "
                "manejo realizado y producción obtenida. "
                "Estos registros permitirán mejorar la calidad "
                "de los datos utilizados por ArvejaAI."
            )
        }

    }
