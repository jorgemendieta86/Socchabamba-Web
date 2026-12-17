# -*- coding: utf-8 -*-
"""Genera el banco de recursos (imagen y enlaces) de las actividades EA.

Cada actividad del catálogo recibe una ilustración propia y cuatro enlaces de
interés: dos recursos complementarios del área, una búsqueda temática de videos
en YouTube y una búsqueda de artículos de consulta. El resultado se guarda en
recursos.json, indexado por identificador de actividad.
"""
import json
import re
import unicodedata
from pathlib import Path
from urllib.parse import quote_plus

HERE = Path(__file__).resolve().parent
CATALOGO = HERE / "catalogo.json"
SALIDA = HERE / "recursos.json"
FECHA = "2026-12-17"

RECURSOS_URL = {
    "khan_arithmetic": ("Khan Academy · Aritmética", "Khan Academy", "Práctica interactiva",
                        "https://es.khanacademy.org/math/arithmetic"),
    "khan_fractions": ("Khan Academy · Fracciones", "Khan Academy", "Práctica interactiva",
                       "https://es.khanacademy.org/math/arithmetic/fraction-arithmetic"),
    "khan_decimals": ("Khan Academy · Números decimales", "Khan Academy", "Práctica interactiva",
                      "https://es.khanacademy.org/math/arithmetic/decimals"),
    "khan_prealgebra": ("Khan Academy · Preálgebra", "Khan Academy", "Práctica interactiva",
                        "https://es.khanacademy.org/math/pre-algebra"),
    "khan_percent": ("Khan Academy · Razones, tasas y porcentajes", "Khan Academy", "Práctica interactiva",
                     "https://es.khanacademy.org/math/pre-algebra/pre-algebra-ratios-rates"),
    "khan_algebra": ("Khan Academy · Álgebra", "Khan Academy", "Práctica interactiva",
                     "https://es.khanacademy.org/math/algebra"),
    "khan_equations": ("Khan Academy · Ecuaciones lineales", "Khan Academy", "Práctica interactiva",
                       "https://es.khanacademy.org/math/algebra/one-variable-linear-equations"),
    "khan_systems": ("Khan Academy · Sistemas de ecuaciones", "Khan Academy", "Práctica interactiva",
                     "https://es.khanacademy.org/math/algebra/systems-of-eq-and-ineq"),
    "khan_quadratics": ("Khan Academy · Ecuaciones cuadráticas", "Khan Academy", "Práctica interactiva",
                        "https://es.khanacademy.org/math/algebra/quadratics"),
    "khan_functions": ("Khan Academy · Funciones", "Khan Academy", "Práctica interactiva",
                       "https://es.khanacademy.org/math/algebra/algebra-functions"),
    "khan_algebra2": ("Khan Academy · Álgebra 2", "Khan Academy", "Práctica interactiva",
                      "https://es.khanacademy.org/math/algebra2"),
    "khan_precalculus": ("Khan Academy · Precálculo", "Khan Academy", "Práctica interactiva",
                         "https://es.khanacademy.org/math/precalculus"),
    "khan_geometry": ("Khan Academy · Geometría", "Khan Academy", "Práctica interactiva",
                      "https://es.khanacademy.org/math/geometry"),
    "khan_basic_geometry": ("Khan Academy · Geometría básica", "Khan Academy", "Práctica interactiva",
                            "https://es.khanacademy.org/math/basic-geometry"),
    "khan_area": ("Khan Academy · Área y perímetro", "Khan Academy", "Práctica interactiva",
                  "https://es.khanacademy.org/math/basic-geometry/basic-geometry-area-perimeter"),
    "khan_volume": ("Khan Academy · Volumen y área superficial", "Khan Academy", "Práctica interactiva",
                    "https://es.khanacademy.org/math/geometry/hs-geo-solids"),
    "khan_statistics": ("Khan Academy · Estadística y probabilidad", "Khan Academy", "Práctica interactiva",
                        "https://es.khanacademy.org/math/statistics-probability"),
    "khan_probability": ("Khan Academy · Probabilidad", "Khan Academy", "Práctica interactiva",
                         "https://es.khanacademy.org/math/probability"),
    "geogebra": ("GeoGebra · Geometría, álgebra y datos", "GeoGebra", "Simulador",
                 "https://www.geogebra.org/"),
    "geogebra_graphing": ("GeoGebra · Graficadora y funciones", "GeoGebra", "Simulador",
                          "https://www.geogebra.org/graphing"),
    "geogebra_geometry": ("GeoGebra · Geometría interactiva", "GeoGebra", "Simulador",
                          "https://www.geogebra.org/geometry"),
    "rae": ("Real Academia Española · Diccionario y recursos", "RAE", "Material complementario",
            "https://www.rae.es/"),
    "rae_dpd": ("RAE · Diccionario panhispánico de dudas", "RAE", "Artículo de consulta",
                "https://www.rae.es/dpd/"),
    "cvc": ("Centro Virtual Cervantes · Lengua y literatura", "Instituto Cervantes", "Material complementario",
            "https://cvc.cervantes.es/"),
    "cvc_literatura": ("Centro Virtual Cervantes · Literatura", "Instituto Cervantes", "Material complementario",
                       "https://cvc.cervantes.es/literatura/"),
    "bnp": ("Biblioteca Nacional del Perú · Lectura y cultura", "Biblioteca Nacional del Perú", "Material complementario",
            "https://www.bnp.gob.pe/"),
    "fundeu": ("FundéuRAE · Recomendaciones de escritura", "FundéuRAE", "Artículo de consulta",
               "https://www.fundeu.es/"),
    "perueduca": ("PerúEduca · Recursos para estudiantes", "Ministerio de Educación del Perú", "Material complementario",
                  "https://www.perueduca.pe/"),
    "khan_science": ("Khan Academy · Ciencia", "Khan Academy", "Práctica interactiva",
                     "https://es.khanacademy.org/science"),
    "khan_biology": ("Khan Academy · Biología", "Khan Academy", "Práctica interactiva",
                     "https://es.khanacademy.org/science/biology"),
    "khan_physics": ("Khan Academy · Física", "Khan Academy", "Práctica interactiva",
                     "https://es.khanacademy.org/science/physics"),
    "khan_chemistry": ("Khan Academy · Química", "Khan Academy", "Práctica interactiva",
                       "https://es.khanacademy.org/science/chemistry"),
    "khan_earth": ("Khan Academy · Ciencias de la Tierra y del espacio", "Khan Academy", "Práctica interactiva",
                   "https://es.khanacademy.org/science/earth-and-space-science"),
    "nasa": ("NASA Ciencia · Noticias y recursos en español", "NASA", "Artículo de consulta",
             "https://ciencia.nasa.gov/"),
    "senamhi": ("SENAMHI · Clima, tiempo y riesgos", "SENAMHI", "Material complementario",
                "https://www.senamhi.gob.pe/"),
    "midagri": ("MIDAGRI · Suelos, agua y producción agraria", "MIDAGRI", "Material complementario",
                "https://www.gob.pe/midagri"),
    "minedu": ("Ministerio de Educación del Perú · Recursos y orientaciones", "MINEDU", "Material complementario",
               "https://www.gob.pe/minedu"),
    "cultura": ("Ministerio de Cultura · Patrimonio y artes", "Ministerio de Cultura del Perú", "Material complementario",
                "https://www.gob.pe/cultura"),
    "inei": ("INEI · Estadísticas del Perú", "INEI", "Artículo de consulta",
             "https://www.inei.gob.pe/"),
    "bcrp": ("BCRP · Educación financiera y economía", "Banco Central de Reserva del Perú", "Material complementario",
             "https://www.bcrp.gob.pe/"),
    "bbc_learning": ("BBC Learning English · Lecciones de inglés", "BBC", "Material complementario",
                     "https://www.bbc.co.uk/learningenglish"),
    "bbc_6min": ("BBC Learning English · 6 Minute English", "BBC", "Material complementario",
                 "https://www.bbc.co.uk/learningenglish/english/features/6-minute-english"),
    "british_council": ("British Council · LearnEnglish", "British Council", "Material complementario",
                        "https://learnenglish.britishcouncil.org/"),
    "cambridge": ("Cambridge Dictionary · Diccionario y pronunciación", "Cambridge University Press", "Material complementario",
                  "https://dictionary.cambridge.org/es/"),
    "cambridge_grammar": ("Cambridge Dictionary · Gramática inglesa", "Cambridge University Press", "Artículo de consulta",
                          "https://dictionary.cambridge.org/grammar/british-grammar/"),
    "who_activity": ("OMS · Actividad física", "Organización Mundial de la Salud", "Artículo de consulta",
                     "https://www.who.int/es/news-room/fact-sheets/detail/physical-activity"),
    "minsa": ("MINSA · Salud y prevención", "Ministerio de Salud del Perú", "Material complementario",
              "https://www.gob.pe/minsa"),
    "arts_culture": ("Google Arts & Culture · Artes y patrimonio", "Google Arts & Culture", "Material complementario",
                     "https://artsandculture.google.com/"),
    "unicef": ("UNICEF Perú · Derechos de niñas, niños y adolescentes", "UNICEF", "Material complementario",
               "https://www.unicef.org/peru/"),
    "defensoria": ("Defensoría del Pueblo · Derechos y ciudadanía", "Defensoría del Pueblo del Perú", "Material complementario",
                   "https://www.defensoria.gob.pe/"),
    "jne": ("Jurado Nacional de Elecciones · Educación cívica", "JNE", "Material complementario",
            "https://www.jne.gob.pe/"),
    "vatican": ("Santa Sede · Documentos y enseñanzas", "Vaticano", "Material complementario",
                "https://www.vatican.va/content/vatican/es.html"),
    "caritas": ("Cáritas del Perú · Solidaridad y servicio", "Cáritas del Perú", "Material complementario",
                "https://caritas.org.pe/"),
    "iglesia": ("Iglesia Católica del Perú · Noticias y reflexiones", "Iglesia Católica del Perú", "Material complementario",
                "https://www.iglesia.org.pe/"),
}

MAT_POR_GRADO = {
    "cantidad": {
        "1": ("khan_arithmetic", "geogebra"),
        "2": ("khan_prealgebra", "geogebra"),
        "3": ("khan_algebra", "geogebra"),
        "4": ("khan_algebra2", "geogebra"),
        "5": ("khan_precalculus", "geogebra"),
    },
    "regularidad": {
        "1": ("khan_arithmetic", "geogebra"),
        "2": ("khan_prealgebra", "geogebra"),
        "3": ("khan_algebra", "geogebra"),
        "4": ("khan_algebra2", "geogebra"),
        "5": ("khan_precalculus", "geogebra"),
    },
    "forma": {
        "1": ("khan_basic_geometry", "geogebra"),
        "2": ("khan_basic_geometry", "geogebra"),
        "3": ("khan_geometry", "geogebra"),
        "4": ("khan_geometry", "geogebra"),
        "5": ("khan_precalculus", "geogebra"),
    },
    "datos": {
        "1": ("khan_statistics", "geogebra"),
        "2": ("khan_statistics", "geogebra"),
        "3": ("khan_statistics", "geogebra"),
        "4": ("khan_statistics", "geogebra"),
        "5": ("khan_statistics", "geogebra"),
    },
}

AREA_EXTRAS = {
    "com": {
        "oral": ("cvc", "perueduca", "bnp"),
        "lectura": ("bnp", "cvc", "perueduca"),
        "escritura": ("fundeu", "cvc", "bnp"),
    },
    "cyt": {
        "indaga": ("khan_science", "nasa", "perueduca"),
        "explica": ("khan_biology", "nasa", "senamhi"),
        "disena": ("perueduca", "minedu", "midagri"),
    },
    "social": {
        "historia": ("bnp", "cultura", "inei"),
        "ambiente": ("senamhi", "midagri", "inei"),
        "economia": ("bcrp", "inei", "minedu"),
    },
    "ingles": {
        "oral": ("bbc_learning", "cambridge", "perueduca"),
        "lectura": ("bbc_learning", "cambridge", "perueduca"),
        "escritura": ("bbc_learning", "cambridge", "perueduca"),
    },
    "fisica": {
        "motricidad": ("who_activity", "perueduca", "minedu"),
        "salud": ("who_activity", "minsa", "perueduca"),
        "sociomotriz": ("perueduca", "minedu", "who_activity"),
    },
    "ept": {
        "proyecto": ("perueduca", "minedu", "midagri"),
    },
    "arte": {
        "aprecia": ("arts_culture", "cultura", "bnp"),
        "crea": ("cultura", "arts_culture", "perueduca"),
    },
    "dpcc": {
        "identidad": ("unicef", "defensoria", "minedu"),
        "convive": ("defensoria", "jne", "unicef"),
    },
    "religion": {
        "identidad": ("vatican", "caritas", "iglesia"),
        "encuentro": ("caritas", "iglesia", "vatican"),
    },
}

HINTS = {
    "mat": "matemática secundaria",
    "com": "comunicación secundaria",
    "cyt": "ciencia y tecnología secundaria",
    "social": "ciencias sociales secundaria",
    "ingles": "English lesson secondary",
    "fisica": "educación física secundaria",
    "ept": "emprendimiento escolar",
    "arte": "arte y cultura secundaria",
    "dpcc": "ciudadanía secundaria",
    "religion": "educación religiosa secundaria",
}

TEMA_RULES = [
    # Matemática
    ("mat", "cantidad", r"fracci|decimal|redonde|notacion cientifica|potencia|raiz|radic",
     "fracciones decimales notación científica potencias", ("khan_fractions", "khan_decimals")),
    ("mat", "cantidad", r"porcentaje|tasa|descuento|proporci|regla de tres|precio unitario|equivalencia|conversion|razon",
     "porcentajes tasas proporcionalidad regla de tres", ("khan_percent", "khan_prealgebra")),
    ("mat", "cantidad", r"temperatura|recta numerica|numero|masa|kilo|medida|medicion|unidad|magnitud|bolsa|saldo|presupuesto|ahorro|ahorr|gasto|prestamo|costo|compra|venta|feria|velocidad|raiz|raices",
     "números enteros recta numérica operaciones y medidas", ("khan_arithmetic", "geogebra")),
    ("mat", "regularidad", r"sistema de ecuaciones|ecuacion|incognita|despej|igualdad|reparto|restriccion|kermes",
     "sistemas de ecuaciones y ecuaciones lineales", ("khan_systems", "khan_equations")),
    ("mat", "regularidad", r"cuadratic|parabola|vertice|funcion|modelo|crecimiento|pronostico|trayectoria|parametro|equilibrio|tarifa|optimizacion|maxim|no lineal|tabla de costos|tasa de cambio|contraejemplo",
     "funciones cuadráticas modelos matemáticos", ("khan_quadratics", "khan_functions")),
    ("mat", "regularidad", r"patron|sucesion|secuencia|regularidad|combinaci|progresion|mosaico|cenefa|asamblea|distancia|velocidad|tiempo|paquete|unidad suelta|ritmo|caminata|lado|area",
     "patrones sucesiones y funciones", ("khan_algebra", "khan_functions")),
    ("mat", "forma", r"perimetro|area|escala|volumen|angulo|triangulo|prisma|cono|poligono|figura|simetria|cuerpo|solido|maqueta|seccion|superficie|altura|poste|sombra|baldosa|inaccesible",
     "geometría perímetros áreas volúmenes y semejanza", ("khan_geometry", "khan_area", "khan_volume")),
    ("mat", "forma", r"croquis|mapa|plano|coordenad|ubicaci|trayecto|ruta|transformacion|desplazamiento|movimiento|localizacion|distancia|planta compuesta",
     "coordenadas geometría analítica transformaciones y localización", ("geogebra_geometry", "khan_geometry")),
    ("mat", "datos", r"probabilidad|azar|incertidumbre|ficha|dado|moneda|evento|sorteo|combinatoria",
     "probabilidad y experimentos aleatorios", ("khan_probability", "khan_statistics")),
    ("mat", "datos", r"tabla|frecuencia|moda|mediana|media|grafico|barras|encuesta|muestra|dato|preferencia|lectura|conteo|histograma|variabilidad|muestreo|representatividad|consulta|titular|estadistico|distribucion|demora|tiempo de respuesta",
     "estadística tablas de frecuencia gráficos y medidas", ("khan_statistics", "geogebra")),
    # Comunicación
    ("com", "oral", r"oral|hablad|voz|exposicion|dialogo|entrevista|escucha|pregunta|respuesta|debate|presentacion|discurso|testimonio|explicacion|pasos|aviso|intencion|panel|moderacion|conversacion|foro|deliberativ|audiencia|propuesta|consenso|argumentado|podcast|retroalimentacion",
     "comunicación oral expresión oral y escucha activa", ("cvc", "perueduca")),
    ("com", "lectura", r"poesia|verso|rima|literatura|obra|cuento",
     "literatura poesía y análisis literario", ("cvc_literatura", "bnp")),
    ("com", "lectura", r"cuento|relato|inferencia|contexto|tema|evidencia|pista|significado|texto|lectura|noticia|articulo|columna|editorial|fuente|afiche|aviso|horario|anafora|catafora|cronica|metafora|dossier|posicion|sesgo|titular|razonamiento|engano|carta publica",
     "comprensión lectora inferencia e ideas principales", ("bnp", "cvc", "perueduca")),
    ("com", "escritura", r"ortograf|tilde|puntuaci|acentuaci|gramatic|cohesion|conector|revision|edicion|estilo",
     "ortografía puntuación y revisión de textos", ("fundeu", "rae_dpd", "rae")),
    ("com", "escritura", r"argument|opinion|ensayo|articulo|propuesta|carta|solicitud|reclamo|informe|dossier|editorial|campana|registro|audiencia|protocolo",
     "texto argumentativo carta e informe", ("fundeu", "cvc", "perueduca")),
    ("com", "escritura", r"cuento|relato|postal|descripcion|narraci|anuncio|afiche|instruct|instrucciones|norma|receta|ficha|nota|texto|cronica|noticia|mural|perfil|narrativo|artesano|revista|punto de vista|jornada|consulta estudiantil",
     "escritura creativa relatos descripciones y textos instructivos", ("cvc", "fundeu", "bnp")),
    # Ciencia y Tecnología
    ("cyt", "indaga", r"agua|evaporaci|condensaci|disoluci|mezcla|suelo|erosion|lluvia|absorcion|secado|filtracion|temperatura|enfriamiento|aislamiento|termico|vaso|escorrentia|ladera|ajuste",
     "ciencia experimentos con agua mezclas y suelo", ("khan_chemistry", "khan_earth")),
    ("cyt", "indaga", r"rampa|esfera|movimiento|fuerza|distancia|tiempo|sombra|luz|calor|energia|electric|circuito|sonido|tension|tono|cuerda|reflector|presion|profundidad|botella|resistencia|puente|estructura|modelo|ensayo|escala|aire",
     "física experimentos de movimiento luz energía y sonido", ("khan_physics", "khan_science")),
    ("cyt", "explica", r"planta|seres vivos|ecosistema|biodiversidad|celula|estructura|animal|suelo|bacteri|hongo|organismo|red alimentaria|cadena|red trofica|sequia|herencia|rasgo|meteorizacion",
     "biología seres vivos estructuras y ecosistemas", ("khan_biology", "nasa")),
    ("cyt", "explica", r"agua|ciclo|clima|calor|energia|luz|sonido|materia|mezcla|reaccion|atomo|molecula|electric|fuerza|movimiento|tierra|universo|solar|condensacion|superficie|roca|sedimento|cambio de estado|particula|iluminacion|perdida|geologico|perfil|calidad del aire|aire",
     "física química y ciencias de la Tierra", ("khan_physics", "khan_chemistry", "khan_earth")),
    ("cyt", "disena", r"agua|huerto|riego|suelo|planta|residuo|compost|recicl",
     "tecnología sostenible agua suelo y residuos", ("midagri", "khan_earth", "perueduca")),
    ("cyt", "disena", r"prototipo|soporte|protector|indicador|modelo|maqueta|diseno|constru|material|carton|organizador|reutiliz|senal|funda|separador|atril|pantalla|reflejo|linterna|caja|aislante|cable|lampara|proteccion|fragil|acustico|dispositivo|transporte|hoja|paso accesible|recorrido",
     "diseño y construcción de prototipos tecnológicos", ("perueduca", "minedu", "midagri")),
    # Ciencias Sociales
    ("social", "historia", r"linea de tiempo|fuente|version|permanencia|cambio|antiguo|siglo|histor|relato|memoria|traslado|causa|consecuencia|proceso|cronologia|camino|mapa|servicio|comunidad|discrepancia|carta|testimonio|movilidad|periodizacion|hipotesis|comercial|transformacion",
     "historia fuentes históricas y línea de tiempo", ("bnp", "cultura", "inei")),
    ("social", "ambiente", r"mapa|croquis|plano|ruta|territorio|espacio|ubicaci|ladera|riesgo|senal|simbolo|punto|comunal|zona|acceso|movilidad|transporte|exposicion|recorrido|pendiente|conectividad|centro poblado|vulnerabilidad|maqueta|impacto|microcuenca",
     "geografía mapas territorio y gestión de riesgos", ("senamhi", "midagri", "inei")),
    ("social", "ambiente", r"agua|suelo|ambiente|residuo|clima|ecosistema|riesgo|desastre|contamin",
     "medio ambiente agua suelo y riesgos", ("senamhi", "midagri", "perueduca")),
    ("social", "economia", r"presupuesto|gasto|ahorro|moneda|compra|venta|intercambio|economia|dinero|recurso|finanza|tributo|mercado|precio|oferta|consumo|demanda|servicio|ingreso|credito|financiamiento|riesgo",
     "economía finanzas personales presupuesto y ahorro", ("bcrp", "inei", "minedu")),
    ("social", "economia", r"necesidad|bien|familia|comunidad|clasificacion|eleccion|fondo comun",
     "necesidades bienes servicios y decisiones económicas", ("bcrp", "minedu", "perueduca")),
    # Inglés
    ("ingles", "oral", r"direction|route|map|location|place|time|schedule|hour|day|introduc|greeting|dialogue|classmate|order|fruit|food|stall|describe|clues|role|interview|explain|welcom|record|summar|present|evaluat|discuss|question|moderat|pitch|compar|respond|reflect|announcement|debate|panel|visitor|project|plan|market|seller|instruction|volunteer|briefing|objection|bias|accessib",
     "giving directions introducing yourself daily conversations English", ("bbc_6min", "british_council", "cambridge")),
    ("ingles", "lectura", r"sign|notice|label|caption|rule|reading|clue|inference|text|map|schedule|leaflet|guide|report|infer|feeling|chat|timetable|account|brochure|testimonial|assess|evidence|article|proposal|claim|advertisement|dossier|reliability|recommendation|mobility|viewpoint|bilingual|misleading",
     "reading comprehension English texts signs and notices", ("bbc_learning", "british_council", "cambridge")),
    ("ingles", "escritura", r"writ|note|invitation|message|label|letter|postal|description|email|notice|guide|report|project|leaflet|review|response|describ|route|draft|safety|rule|opinion|column|revis|tourism|policy|brief|formal|informal|advisory",
     "writing in English messages notes and short texts", ("british_council", "cambridge_grammar", "bbc_learning")),
    # Educación Física
    ("fisica", "motricidad", r"circuito|trayectoria|equilibrio|gesto|lanzamiento|secuencia|motricidad|apoyo|movimiento|coordinacion|desplazamiento|reto|control|ritmo|salto|giro|dialogo|gestual|adaptacion|punteria|niveles|composicion|grupal|simetria|contraste|demostracion|variante|accesibilidad|montaje|expresivo|cooperacion|correccion|autonoma|rutina|agilidad|portafolio|ajuste|espacio",
     "circuito motriz equilibrio coordinación y control corporal", ("perueduca", "minedu", "who_activity")),
    ("fisica", "salud", r"salud|esfuerzo|caminata|pausa|hidratacion|postura|activacion|calentamiento|descanso|bienestar|rutina|intensidad|corazon|respira|ejercicio|lluvia|mensaje|enganoso|entrenamiento|bitacora|autorregulacion|recreacion|accesible|auditoria|comercial|rendimiento",
     "actividad física saludable pausa activa e hidratación", ("who_activity", "minsa", "perueduca")),
    ("fisica", "sociomotriz", r"equipo|cooperativ|relevo|juego|pase|turno|incluir|acuerdo|roles|reglas|tactica|tactico|estrategia|participacion|contacto|torneo|informe|decision|mejora|grupo",
     "juegos cooperativos participación y trabajo en equipo", ("perueduca", "minedu", "who_activity")),
    # Educación para el Trabajo
    ("ept", "proyecto", r"huerto|bancal|riego|compost|planta|suelo",
     "proyecto de emprendimiento huerto escolar", ("midagri", "perueduca", "minedu")),
    ("ept", "proyecto", r"prototipo|funda|soporte|organizador|reutiliz|material|carton|tela|empaque|reparacion|producto|diseno|manualidad",
     "diseño de prototipos y productos reutilizables", ("perueduca", "minedu")),
    ("ept", "proyecto", r"servicio|roles|propuesta|feria|intercambio|presupuesto|costo|cliente|usuario|ventas|plan|validacion|prueba|evaluacion|diario|inventario",
     "gestión de proyectos emprendimiento clientes y costos", ("perueduca", "minedu", "bcrp")),
    # Arte y Cultura
    ("arte", "aprecia", r"tejido|color|textura|foto|ritmo|danza|gesto|simbolo|mural|composicion|observ|pieza|obra|artista|artesanal|patrimonio|cultural|musica|sonido|escena|relato visual|relatos visuales|curaduria|imagen|participacion|debate|voz|ausencia|muestra|interpretacion|motivo|destinatario|intervencion|ensayo|curatorial|memoria|circulacion|impacto|juicio|critico|propuesta|publico|defensa|seleccion|evidencia",
     "apreciación artística análisis de obras artes y patrimonio", ("arts_culture", "cultura", "bnp")),
    ("arte", "crea", r"collage|paisaje|silueta|luz|estampado|textura|secuencia|crea|proyecto|mural|diseno|instalacion|composicion|forma|color|sonoro|teatro|danza|obra|sombra|narracion|percusion|maqueta|escenica|cuento|afiche|serigrafico|escena|corporal|patron|ritmico|relato visual|caminata|cartel|critica|coreografia|contraste|bitacora|muestra|multimedia|intervencion|efimera|portafolio|lenguaje artistico",
     "creación artística proyectos expresión y composición visual", ("cultura", "arts_culture", "perueduca")),
    # Desarrollo Personal, Ciudadanía y Cívica
    ("dpcc", "identidad", r"fortaleza|presion|emocion|termometro|respeto|costumbre|limite|identidad|autoestima|decision|autorregulacion|frustracion|consentimiento|valor|estereotipo|pertenencia|historia|dilema|apoyo|personaje nuevo|estrategia|discusion|protocolo|pausa|dictamen|etico|rumor|difusion",
     "identidad personal autoestima emociones y toma de decisiones", ("unicef", "minedu", "defensoria")),
    ("dpcc", "convive", r"acuerdo|turno|just|dialogo|mediacion|necesidad|votacion|democra|participacion|convivencia|conflicto|bien comun|norma|consulta|presupuesto|propuesta|seguimiento|asamblea|biblioteca|regla|derecho|participar|contraste|jornada|plan|cuidado|espacio comun|deliberacion|acceso|material impreso|inclusion|decision|audiencia|rendicion de cuentas|consejo",
     "convivencia democrática participación ciudadana y mediación", ("defensoria", "jne", "unicef")),
    # Educación Religiosa
    ("religion", "identidad", r"dignidad|simbolo|celebracion|parabola|cuidado|respeto|dialogo|relato|acogida|identidad|fe|oracion|doctrina|libertad|justicia|compasion|familia|costumbre|vineta|trato digno|vinculo|servicio|ensenanza cristiana|prejuicio|religioso|hospitalidad|fuente|argumento|inclusion|comunidad|testimonio|curaduria|solidaridad|conviccion",
     "educación religiosa dignidad libertad y diálogo de fe", ("vatican", "iglesia", "caritas")),
    ("religion", "encuentro", r"ayuda|servicio|acogida|reflexion|compromiso|colaboracion|comunitario|solidaridad|projimo|hospitalidad|testimonio|proyecto|plan|jornada|equipo|bitacora|accion solidaria|necesidad|grupo juvenil|coherencia|lider|mediacion|ensenanza|defensa|cuidado|foro",
     "educación religiosa servicio solidaridad y compromiso comunitario", ("caritas", "iglesia", "vatican")),
]

TEMA_DEFECTO = {
    ("mat", "cantidad"): "matemática operaciones números y cantidades",
    ("mat", "regularidad"): "matemática patrones álgebra y funciones",
    ("mat", "forma"): "geometría formas movimiento y localización",
    ("mat", "datos"): "estadística probabilidad y gestión de datos",
    ("com", "oral"): "comunicación oral expresión y escucha",
    ("com", "lectura"): "comprensión lectora textos y literatura",
    ("com", "escritura"): "escritura redacción y ortografía",
    ("cyt", "indaga"): "indagación científica método científico experimentos",
    ("cyt", "explica"): "ciencia seres vivos materia energía y Tierra",
    ("cyt", "disena"): "diseño de soluciones tecnológicas y prototipos",
    ("social", "historia"): "historia fuentes históricas y procesos",
    ("social", "ambiente"): "geografía espacio ambiente y riesgos",
    ("social", "economia"): "economía recursos financieros y presupuesto",
    ("ingles", "oral"): "English speaking and listening practice",
    ("ingles", "lectura"): "English reading comprehension practice",
    ("ingles", "escritura"): "English writing practice",
    ("fisica", "motricidad"): "motricidad coordinación equilibrio educación física",
    ("fisica", "salud"): "actividad física saludable autocuidado",
    ("fisica", "sociomotriz"): "juegos cooperativos habilidades sociomotrices",
    ("ept", "proyecto"): "proyectos de emprendimiento escolar",
    ("arte", "aprecia"): "apreciación artística arte y cultura",
    ("arte", "crea"): "creación artística proyectos de arte",
    ("dpcc", "identidad"): "identidad personal emociones y toma de decisiones",
    ("dpcc", "convive"): "convivencia democrática participación ciudadana",
    ("religion", "identidad"): "educación religiosa dignidad libertad y fe",
    ("religion", "encuentro"): "educación religiosa servicio solidaridad",
}


def _normalizar(texto):
    texto = unicodedata.normalize("NFD", texto.lower())
    return "".join(c for c in texto if unicodedata.category(c) != "Mn")


def _resource(key, destinatario="ambos"):
    titulo, autor, tipo, url = RECURSOS_URL[key]
    return {
        "titulo": titulo,
        "autor": autor,
        "tipo": tipo,
        "anioOriginal": 2026,
        "url": url,
        "destinatario": destinatario,
        "verificadoEl": FECHA,
    }


def _clean_title(title):
    cleaned = re.sub(
        r"\b(simulad[ao]s?|fictici[ao]s?|hipot[ée]tic[ao]s?|inventad[ao]s?|imaginad[ao]s?)\b",
        "",
        title,
        flags=re.IGNORECASE,
    )
    cleaned = re.sub(r"\s+", " ", cleaned).strip(" ,.;")
    return cleaned or title


def _tema(title):
    cleaned = _clean_title(title)
    stop = {"de", "del", "la", "las", "el", "los", "un", "una", "unos", "unas", "para", "por",
            "con", "sin", "en", "entre", "ante", "sobre", "sus", "su", "que", "como", "más"}
    words = [w.strip(".,;:()\"'") for w in cleaned.split() if len(w.strip(".,;:()\"'")) > 3]
    selected = [w for w in words if w.casefold() not in stop]
    return " ".join(selected[:7]) or cleaned


def _regla_tema(area_id, comp_id, title):
    normalizado = _normalizar(title)
    for rule_area, rule_comp, pattern, tema, keys in TEMA_RULES:
        if rule_area == area_id and rule_comp == comp_id and re.search(pattern, normalizado):
            return tema, keys
    return None, ()


def _curated_keys(area_id, comp_id, grade, slot, title, rule_keys):
    if area_id == "mat":
        base = MAT_POR_GRADO[comp_id][grade]
    else:
        base = AREA_EXTRAS[area_id][comp_id]
    rule_ordered = []
    for key in rule_keys:
        if key in RECURSOS_URL and key not in rule_ordered:
            rule_ordered.append(key)
    rest = [key for key in base if key in RECURSOS_URL and key not in rule_ordered]
    if rule_ordered:
        start = (int(slot) - 1) % len(rule_ordered)
        ordered = rule_ordered[start:] + rule_ordered[:start] + rest
    else:
        ordered = list(dict.fromkeys(rest))
        start = (int(slot) - 1) % len(ordered)
        ordered = ordered[start:] + ordered[:start]
    if len(ordered) < 2:
        for key in RECURSOS_URL:
            if key not in ordered:
                ordered.append(key)
            if len(ordered) >= 2:
                break
    return ordered


def _links(area, comp, grade, slot, title):
    tema_regla, rule_keys = _regla_tema(area["id"], comp["id"], title)
    tema = tema_regla or TEMA_DEFECTO.get(
        (area["id"], comp["id"]),
        f"{area['nombre']} {comp['nombre'].lower()}",
    )
    hint = HINTS.get(area["id"], area["nombre"])
    yt_query = f"{tema} {hint}"
    wiki_query = tema

    keys = _curated_keys(area["id"], comp["id"], grade, slot, title, rule_keys)
    curated = [_resource(keys[0]), _resource(keys[1])] if len(keys) > 1 else [_resource(keys[0])]

    yt_url = "https://www.youtube.com/results?search_query=" + quote_plus(yt_query)
    if area["id"] == "ingles":
        wiki_url = "https://en.wikipedia.org/w/index.php?search=" + quote_plus(wiki_query) + "&ns0=1"
        wiki_autor = "Wikipedia in English"
    else:
        wiki_url = "https://es.wikipedia.org/w/index.php?search=" + quote_plus(wiki_query) + "&ns0=1"
        wiki_autor = "Wikipedia en español"

    enlaces = [
        *curated,
        {
            "titulo": f"Videos en YouTube sobre «{tema}»",
            "autor": "YouTube",
            "tipo": "Videos de apoyo",
            "anioOriginal": 2026,
            "url": yt_url,
            "destinatario": "ambos",
            "verificadoEl": FECHA,
        },
        {
            "titulo": f"Artículos de consulta sobre «{tema}»",
            "autor": wiki_autor,
            "tipo": "Artículo de consulta",
            "anioOriginal": 2026,
            "url": wiki_url,
            "destinatario": "ambos",
            "verificadoEl": FECHA,
        },
    ]
    vistos = set()
    unicos = []
    for enlace in enlaces:
        if enlace["url"] in vistos:
            continue
        vistos.add(enlace["url"])
        unicos.append(enlace)
    return unicos


def main():
    data = json.loads(CATALOGO.read_text(encoding="utf-8"))
    recursos = {}
    for area in data["areas"]:
        for comp in area["competencias"]:
            for grade, gdata in comp["grados"].items():
                for slot, title in gdata["actividades"].items():
                    aid = f"{area['id']}-{comp['id']}-{grade}-{slot}"
                    recursos[aid] = {
                        "imagen": {
                            "svg": f"imagenes/{aid}.svg",
                            "png": f"imagenes/{aid}.png",
                            "alt": (
                                f"Ilustración de la actividad «{title}» de {area['nombre']} "
                                f"para {grade}.º de secundaria."
                            ),
                        },
                        "externos": _links(area, comp, grade, slot, title),
                    }
    SALIDA.write_text(json.dumps(recursos, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Recursos escritos: {len(recursos)} actividades")


if __name__ == "__main__":
    main()
