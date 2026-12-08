# -*- coding: utf-8 -*-
"""Fichas automaticas para actividades sin contenido propio.

Cada actividad usa uno de cinco arquetipos (slots 01-05) y un contexto de
area. El titulo del catalogo se incorpora al reto. El resultado es una ficha
completa: reto, pasos, entrega, guia docente, respuestas y rubrica.
"""

import re

AREAS = {
    "cyt": {
        "campo": "un fenomeno natural o tecnologico",
        "proceso": "indagacion cientifica",
        "producto": "conclusion basada en datos",
        "ejemplo": "un experimento, una medicion o una fuente confiable",
        "concepto": "los conceptos cientificos del grado",
    },
    "social": {
        "campo": "un proceso social o historico",
        "proceso": "analisis social",
        "producto": "explicacion con fuentes",
        "ejemplo": "un testimonio, un mapa o una fuente historica",
        "concepto": "los conceptos sociales e historicos del grado",
    },
    "ingles": {
        "campo": "una situacion comunicativa en ingles",
        "proceso": "práctica del idioma",
        "producto": "mensaje comprensible en ingles",
        "ejemplo": "un dialogo, un texto corto o una grabacion",
        "concepto": "el vocabulario y las estructuras del grado",
    },
    "fisica": {
        "campo": "una situacion de movimiento, salud o juego",
        "proceso": "práctica motriz y reflexión",
        "producto": "plan o conclusion sobre el cuerpo y el movimiento",
        "ejemplo": "una rutina, un juego o una medicion sencilla",
        "concepto": "los conceptos de educacion fisica",
    },
    "ept": {
        "campo": "un proyecto o necesidad del entorno",
        "proceso": "diseno de un proyecto",
        "producto": "propuesta de proyecto",
        "ejemplo": "un prototipo, un plan de trabajo o un presupuesto",
        "concepto": "los conceptos de emprendimiento y trabajo",
    },
    "arte": {
        "campo": "una manifestacion artistica o cultural",
        "proceso": "apreciacion o creacion artistica",
        "producto": "obra o comentario critico",
        "ejemplo": "una imagen, una música o una práctica artística",
        "concepto": "los elementos del lenguaje artistico",
    },
    "dpcc": {
        "campo": "una situacion de convivencia o ciudadania",
        "proceso": "reflexion etica y ciudadana",
        "producto": "postura fundamentada",
        "ejemplo": "un caso, una norma o un testimonio",
        "concepto": "los conceptos de convivencia y derechos",
    },
    "religion": {
        "campo": "una experiencia de fe o de convivencia",
        "proceso": "reflexion religiosa",
        "producto": "reflexion personal y comunitaria",
        "ejemplo": "un relato, un testimonio o una práctica",
        "concepto": "los valores y ensenanzas del area",
    },
}

GENERIC = {
    "campo": "una situacion del area",
    "proceso": "analisis y reflexion",
    "producto": "respuesta fundamentada",
    "ejemplo": "un caso, un dato o un testimonio",
    "concepto": "los conceptos del grado",
}

SLOTS = [
    {
        "tarea": "Explora y describe la situacion '{title}', registra lo que observas y formula una pregunta de {proceso}.",
        "evidencia": "Registro de al menos tres observaciones, una relacion o cambio senalado y una pregunta formulada.",
        "apoyo": "Tabla de observacion con columnas para lo que se ve, lo que cambia y lo que se pregunta.",
        "reto": [
            "Trabaja con la situacion '{title}'. Los datos son simulados.",
            "Observa los elementos de {campo} y anota lo que cambia o llama tu atencion.",
        ],
        "steps": [
            "Observa la situacion y registra al menos tres elementos que puedas describir.",
            "Identifica qué cambia, qué se mantiene o qué relación parece existir.",
            "Usa vocabulario de {area} para describir lo observado.",
            "Formula una pregunta que pueda responderse con datos o fuentes.",
        ],
        "entrega": ["Entrega el registro de observaciones y la pregunta formulada."],
        "proposito": "Observa y describe {campo}, usando vocabulario del área y formulando una pregunta verificable.",
        "evidencia_docente": "Registro con tres elementos, una relacion o cambio senalado y una pregunta pertinente.",
        "secuencia": [
            ("Modelado breve (10 min).", "Describe con el grupo un ejemplo de {campo} y muestra como distinguir lo observado de lo interpretado."),
            ("Practica en parejas (20 min).", "Una persona describe y la otra formula preguntas. Luego registran juntas."),
            ("Cierre (15 min).", "Pide compartir una pregunta y evaluar si se puede responder con datos o fuentes."),
        ],
        "respuestas": [
            "Se espera un registro con al menos tres elementos concretos de la situacion.",
            "La pregunta debe ser abierta y verificable, no una opinion.",
            "El vocabulario debe corresponder a {area}.",
        ],
        "criterios": [
            ["Observa y registra", "No registra elementos.", "Registra uno o dos elementos sin detalle.", "Registra tres elementos pertinentes.", "Distingue observacion de interpretacion."],
            ["Describe con vocabulario", "Usa terminos vagos.", "Usa pocos terminos del area.", "Emplea vocabulario adecuado.", "Precisa y relaciona conceptos."],
            ["Formula una pregunta", "No formula pregunta.", "La pregunta es cerrada o no se relaciona.", "Formula una pregunta pertinente.", "La pregunta orienta una indagacion verificable."],
        ],
    },
    {
        "tarea": "Explica como se relacionan los elementos de '{title}' y justifica con un ejemplo de {ejemplo}.",
        "evidencia": "Explicacion con una relacion de causa o consecuencia, un ejemplo y una conclusion.",
        "apoyo": "Esquema de causa y efecto con conectores explicativos.",
        "reto": [
            "Explica por qué ocurre o cómo se relaciona lo que plantea '{title}'. Los datos son simulados.",
            "Usa {concepto} para sostener tu explicacion.",
        ],
        "steps": [
            "Identifica el hecho o la situacion que vas a explicar.",
            "Senala al menos una causa y una consecuencia.",
            "Relaciona la explicacion con {concepto}.",
            "Agrega un ejemplo y redacta una conclusion.",
        ],
        "entrega": ["Entrega la explicacion con la causa, la consecuencia, el ejemplo y la conclusion."],
        "proposito": "Explica relaciones de causa o consecuencia en {campo}, usando conceptos del área.",
        "evidencia_docente": "Explicacion con causa, consecuencia, un ejemplo pertinente y conclusion.",
        "secuencia": [
            ("Modelado breve (10 min).", "Muestra con el grupo un ejemplo de causa y consecuencia en {campo}. Distingue explicar de describir."),
            ("Practica en parejas (20 min).", "Una persona propone una causa y la otra una consecuencia. Juntas redactan la explicacion."),
            ("Cierre (15 min).", "Pide leer una explicacion y comprobar si el ejemplo sostiene la relacion propuesta."),
        ],
        "respuestas": [
            "Se espera una explicacion con al menos una causa y una consecuencia claras.",
            "El ejemplo debe pertenecer a {campo} y ayudar a comprender la relacion.",
            "La conclusion debe retomar la explicacion sin introducir ideas nuevas.",
        ],
        "criterios": [
            ["Explica la relacion", "No distingue causa y consecuencia.", "Menciona una causa sin relacion.", "Presenta causa y consecuencia coherentes.", "Explica la relacion con precision."],
            ["Usa conceptos y ejemplo", "No usa conceptos del area.", "El ejemplo no se relaciona.", "Usa un concepto y un ejemplo pertinentes.", "Integra conceptos y ejemplo para sostener la explicacion."],
            ["Concluye", "No concluye.", "La conclusion repite el ejemplo.", "Cierra retomando la explicacion.", "La conclusion sintetiza y responde a la pregunta inicial."],
        ],
    },
    {
        "tarea": "Analiza los datos de '{title}', organízalos en una tabla y extrae una conclusión.",
        "evidencia": "Tabla con datos organizados, comparacion de valores y conclusion.",
        "apoyo": "Pauta para construir una tabla y comparar datos.",
        "reto": [
            "Analiza los datos de la situacion '{title}'. Los datos son simulados.",
            "Organiza la informacion y compara los valores para responder.",
        ],
        "steps": [
            "Extrae los datos que aparecen en la situacion.",
            "Organiza los datos en una tabla con titulos claros.",
            "Compara los valores y senala el mayor, el menor o una tendencia.",
            "Escribe una conclusion que responda a la pregunta.",
        ],
        "entrega": ["Entrega la tabla, la comparacion y la conclusion."],
        "proposito": "Organiza y analiza datos de {campo}, compara valores y concluye.",
        "evidencia_docente": "Tabla ordenada, comparacion pertinente y conclusion basada en los datos.",
        "secuencia": [
            ("Modelado breve (10 min).", "Muestra como pasar de una lista de datos a una tabla y como comparar dos valores."),
            ("Practica en parejas (20 min).", "Una persona ordena los datos y la otra revisa la comparacion. Juntas escriben la conclusion."),
            ("Cierre (15 min).", "Pide comprobar si la conclusion se sostiene con la tabla y no con una opinion."),
        ],
        "respuestas": [
            "La tabla debe tener titulos y datos completos.",
            "La comparacion debe senalar diferencias o tendencias visibles.",
            "La conclusion debe derivarse de los datos y responder a la situacion.",
        ],
        "criterios": [
            ["Organiza los datos", "No organiza la información.", "La tabla está incompleta o desordenada.", "Construye una tabla clara con los datos.", "La tabla permite comparar y detectar tendencias."],
            ["Compara los datos", "No compara.", "Compara sin criterio.", "Senala diferencias o tendencias.", "Interpreta la comparacion con precision."],
            ["Concluye", "No concluye.", "La conclusion no usa los datos.", "Concluye a partir de la tabla.", "La conclusion responde y reconoce limites de los datos."],
        ],
    },
    {
        "tarea": "Disena una propuesta o modelo para '{title}' y explica como comprobarias que funciona.",
        "evidencia": "Propuesta con objetivo, acciones, recursos y criterio de comprobacion.",
        "apoyo": "Esquema de propuesta y una lista de criterios de viabilidad.",
        "reto": [
            "Disena una propuesta o modelo para atender la situacion '{title}'. Los datos son simulados.",
            "Tu propuesta debe ser viable y comprobable.",
        ],
        "steps": [
            "Define el objetivo de la propuesta en una frase.",
            "Describe al menos tres acciones para lograrlo.",
            "Indica los recursos o apoyos necesarios.",
            "Explica como comprobarias si la propuesta funciono.",
        ],
        "entrega": ["Entrega la propuesta con objetivo, acciones, recursos y criterio de comprobacion."],
        "proposito": "Diseña una propuesta o modelo para {campo}, con acciones y criterios de comprobación.",
        "evidencia_docente": "Propuesta con objetivo claro, acciones, recursos y criterio de evaluacion.",
        "secuencia": [
            ("Modelado breve (10 min).", "Muestra la diferencia entre una idea general y una propuesta con acciones y criterios."),
            ("Practica en parejas (20 min).", "Cada pareja define el objetivo y las acciones, y luego revisa la viabilidad."),
            ("Cierre (15 min).", "Pide comprobar si la propuesta se puede evaluar y qué indicador usarían."),
        ],
        "respuestas": [
            "El objetivo debe ser concreto y alcanzable.",
            "Las acciones deben indicar qué se hará y quién lo hará.",
            "El criterio de comprobacion debe permitir saber si la propuesta funciono.",
        ],
        "criterios": [
            ["Define el objetivo", "No hay objetivo.", "El objetivo es vago.", "Formula un objetivo claro.", "El objetivo orienta las acciones."],
            ["Propone acciones", "No propone acciones.", "Las acciones no se relacionan con el objetivo.", "Propone acciones coherentes y recursos.", "Las acciones son viables y estan organizadas."],
            ["Evalua la propuesta", "No propone evaluacion.", "La evaluacion es una opinion.", "Define un criterio de comprobacion.", "El criterio permite mejorar la propuesta."],
        ],
    },
    {
        "tarea": "Argumenta una postura sobre '{title}' con dos razones y una conclusion.",
        "evidencia": "Tesis, dos argumentos con evidencia y conclusion.",
        "apoyo": "Esquema de argumento y una lista de conectores para opinar y concluir.",
        "reto": [
            "Argumenta una postura sobre '{title}'. Los datos son simulados.",
            "Sosten tu postura con razones y evidencia, no solo con opiniones.",
        ],
        "steps": [
            "Formula una tesis clara sobre la situacion.",
            "Presenta dos razones o argumentos que la sostengan.",
            "Acompaña cada razon con un dato, ejemplo o fuente.",
            "Cierra con una conclusion que retome la tesis.",
        ],
        "entrega": ["Entrega la tesis, los dos argumentos con evidencia y la conclusion."],
        "proposito": "Argumenta una postura sobre {campo}, sustentándola con evidencia.",
        "evidencia_docente": "Tesis, dos argumentos con evidencia y conclusion coherente.",
        "secuencia": [
            ("Modelado breve (10 min).", "Muestra la diferencia entre una opinion y un argumento con evidencia."),
            ("Practica en parejas (20 min).", "Cada pareja formula la tesis y busca dos evidencias. Luego escribe la conclusion."),
            ("Cierre (15 min).", "Pide leer tesis y conclusion y comprobar si se corresponden."),
        ],
        "respuestas": [
            "La tesis debe ser una postura discutible y clara.",
            "Cada argumento debe incluir una razon y una evidencia.",
            "La conclusion debe retomar la tesis sin introducir un tema nuevo.",
        ],
        "criterios": [
            ["Formula la tesis", "No hay postura.", "La tesis es confusa.", "La tesis es clara y discutible.", "La tesis anticipa la organizacion del texto."],
            ["Argumenta con evidencia", "No presenta argumentos.", "Presenta opiniones sin evidencia.", "Presenta dos argumentos con evidencia.", "Relaciona evidencia y tesis con precision."],
            ["Concluye", "No concluye.", "La conclusion repite la tesis sin sentido.", "Cierra retomando la tesis.", "La conclusion integra los argumentos y proyecta una accion."],
        ],
    },
]

REPLACEMENTS = {
    "\u2013": "-",
    "\u2014": "-",
    "\u2018": "'",
    "\u2019": "'",
    "\u201c": '"',
    "\u201d": '"',
    "\u2026": "...",
    "\u2192": "->",
    "\u2265": ">=",
    "\u2264": "<=",
    "\u2248": "aprox. ",
    "\u221a": "raiz de ",
}


TEXT_FIXES = {
    "como": "cómo",
    "situacion": "situación",
    "observacion": "observación",
    "atencion": "atención",
    "senalado": "señalado",
    "precision": "precisión",
    "interpretacion": "interpretación",
    "accion": "acción",
    "opinion": "opinión",
    "terminos": "términos",
    "estan": "están",
    "razon": "razón",
    "sustentandola": "sustentándola",
    "ingles": "inglés",
    "area": "área",
    "Evalua": "Evalúa",
    "Sosten": "Sostén",
    "relacion": "relación",
    "conclusion": "conclusión",
    "medicion": "medición",
    "cientifica": "científica",
    "cientificos": "científicos",
    "indagacion": "indagación",
    "fenomeno": "fenómeno",
    "tecnologico": "tecnológico",
    "ensenanzas": "enseñanzas",
    "senalar": "señalar",
    "senala": "señala",
    "disena": "diseña",
    "Disena": "Diseña",
    "disenar": "diseñar",
    "diseno": "diseño",
    "Senala": "Señala",
    "Explicacion": "Explicación",
    "educacion": "educación",
    "fisica": "física",
    "analisis": "análisis",
    "dialogo": "diálogo",
    "grabacion": "grabación",
    "artistica": "artística",
    "artistico": "artístico",
    "apreciacion": "apreciación",
    "creacion": "creación",
    "critico": "crítico",
    "reflexion": "reflexión",
    "etica": "ética",
    "ciudadania": "ciudadanía",
    "informacion": "información",
    "comparacion": "comparación",
    "organizacion": "organización",
    "explicacion": "explicación",
    "evaluacion": "evaluación",
    "comprobacion": "comprobación",
    "titulos": "títulos",
    "limites": "límites",
    "historico": "histórico",
    "historicos": "históricos",
    "historica": "histórica",
    "musica": "música",
    "manifestacion": "manifestación",
    "sera": "será",
    "haria": "haría",
    "comprobarias": "comprobarías",
    "usarian": "usarían",
    "funciono": "funcionó",
}


def _safe(value):
    if isinstance(value, str):
        for original, replacement in REPLACEMENTS.items():
            value = value.replace(original, replacement)
        for original, replacement in TEXT_FIXES.items():
            value = re.sub(r"\b" + re.escape(original) + r"\b", replacement, value)
        return "".join(char if ord(char) <= 255 else "?" for char in value)
    if isinstance(value, list):
        return [_safe(item) for item in value]
    if isinstance(value, tuple):
        return tuple(_safe(item) for item in value)
    if isinstance(value, dict):
        return {key: _safe(item) for key, item in value.items()}
    return value


_PLACEHOLDER = re.compile(r"\{[a-z]+\}")


def _clean(value):
    if isinstance(value, str):
        for original, replacement in REPLACEMENTS.items():
            value = value.replace(original, replacement)
        return "".join(char if ord(char) <= 255 else "?" for char in value)
    if isinstance(value, list):
        return [_clean(item) for item in value]
    if isinstance(value, tuple):
        return tuple(_clean(item) for item in value)
    if isinstance(value, dict):
        return {key: _clean(item) for key, item in value.items()}
    return value


def _safe_template(value):
    if isinstance(value, str):
        tokens = []

        def keep(match):
            tokens.append(match.group(0))
            return f"\x00{len(tokens) - 1}\x00"

        text = _PLACEHOLDER.sub(keep, value)
        text = _safe(text)
        for index, token in enumerate(tokens):
            text = text.replace(f"\x00{index}\x00", token)
        return text
    if isinstance(value, list):
        return [_safe_template(item) for item in value]
    if isinstance(value, tuple):
        return tuple(_safe_template(item) for item in value)
    if isinstance(value, dict):
        return {key: _safe_template(item) for key, item in value.items()}
    return value


def _format(value, context):
    if isinstance(value, str):
        return value.format(**context)
    if isinstance(value, list):
        return [_format(item, context) for item in value]
    if isinstance(value, tuple):
        return tuple(_format(item, context) for item in value)
    if isinstance(value, dict):
        return {key: _format(item, context) for key, item in value.items()}
    return value


def construir_auto(meta, propios=()):
    """Devuelve las fichas de las actividades que aun no son 'lista'.

    ``meta`` incluye el estado de cada actividad. ``propios`` son los ids que
    ya tienen contenido escrito a mano y no deben reemplazarse.
    """
    propios = set(propios)
    fichas = {}
    for aid, item in meta.items():
        if item.get("state") == "lista" or aid in propios:
            continue
        slot = int(aid.rsplit("-", 1)[1])
        base = _safe_template(SLOTS[slot - 1])
        context = {
            "title": _clean(item["title"]),
            "area": _clean(item["area"]),
            "competence": _clean(item["competence"]),
            "grade": item["grade"],
        }
        context.update({key: _safe(value) for key, value in AREAS.get(aid.split("-", 1)[0], GENERIC).items()})
        entry = {
            "id": aid,
            "grade": item["grade"],
            "tarea": base["tarea"],
            "evidencia": base["evidencia"],
            "apoyo": base["apoyo"],
            "student": {
                "reto": base["reto"],
                "table": None,
                "steps": base["steps"],
                "entrega": base["entrega"],
            },
            "teacher": {
                "proposito": base["proposito"],
                "evidencia": base["evidencia_docente"],
                "secuencia": base["secuencia"],
                "respuestas": base["respuestas"],
                "criterios": base["criterios"],
            },
        }
        fichas[aid] = _format(entry, context)
    return fichas
