# -*- coding: utf-8 -*-
"""Genera las fichas estudiante y guías docentes (DOCX y PDF) del catálogo EA.

Uso:
    python aprendizaje/ea/_tools/generar_material.py

Los contenidos viven en CONTENIDO. Cada actividad produce cuatro archivos en
aprendizaje/ea/materiales/<id>/: estudiante.docx, estudiante.pdf,
docente.docx y docente.pdf.
"""
import json
import sys
from pathlib import Path
from xml.sax.saxutils import escape

from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
MAT = ROOT / "aprendizaje" / "ea" / "materiales"
LOGO = ROOT / "img" / "logo.png"
CATALOGO = HERE / "catalogo.json"
NUEVAS_FICHAS = HERE / "nuevas_fichas.json"
YEAR = 2027
MINUTES = 45

from plantillas import CONTENIDO as CONTENIDO_NUEVO  # noqa: E402
from plantillas_auto import construir_auto  # noqa: E402

CONTENIDO = [
    {
        "id": "mat-regularidad-3-01",
        "title": "Dos restricciones de compra para una kermés",
        "grade": "3",
        "tarea": "Modela con dos ecuaciones el costo de jugos y sándwiches en una kermés y calcula el precio unitario de cada producto.",
        "evidencia": "Sistema de ecuaciones planteado, solución verificada en ambas compras e interpretación de los precios.",
        "apoyo": "Tabla para definir variables y un ejemplo resuelto con otros datos antes de resolver el sistema.",
        "student": {
            "reto": [
                "En la kermés de una escuela, dos equipos compran jugos y sándwiches a precios fijos. Los datos son simulados.",
            ],
            "table": {
                "headers": ["Equipo", "Jugos", "Sándwiches", "Total pagado"],
                "rows": [
                    ["Equipo A", "3", "2", "S/ 24"],
                    ["Equipo B", "2", "5", "S/ 38"],
                ],
            },
            "steps": [
                "Define qué representa cada variable. Por ejemplo, x para el precio de un jugo y y para el de un sándwich.",
                "Escribe una ecuación por cada equipo usando las cantidades y el total pagado.",
                "Resuelve el sistema por el método que prefieras. Muestra los pasos y conserva las unidades.",
                "Comprueba los precios en las dos ecuaciones y explica qué significa la solución para la kermés.",
            ],
            "entrega": [
                "Entrega el sistema con las variables definidas, la solución paso a paso y la verificación en ambas compras. Agrega una frase que interprete los precios encontrados.",
            ],
        },
        "teacher": {
            "proposito": "Traduce dos condiciones de compra a un sistema de ecuaciones y contrasta la solución con la situación de la kermés.",
            "evidencia": "Sistema planteado, solución por eliminación o igualación y verificación en ambas compras.",
            "secuencia": [
                ("Modelado breve (10 min).", "Escribe con el grupo un sistema con otros precios. Define las variables en voz alta y muestra por qué cada ecuación representa una compra."),
                ("Práctica en parejas (20 min).", "Una persona plantea el sistema y la otra resuelve; luego cambian de rol y comprueban. Ofrece una tabla de doble entrada para ordenar las cantidades."),
                ("Cierre (15 min).", "Pide que sustituyan los precios hallados en las dos ecuaciones. Si el total no coincide, vuelve a preguntar qué representa cada variable."),
            ],
            "respuestas": [
                "Sistema: 3x + 2y = 24 y 2x + 5y = 38.",
                "Solución: x = 4 y y = 6. El jugo cuesta S/ 4 y el sándwich S/ 6.",
                "Verificación: 3(4) + 2(6) = 24 y 2(4) + 5(6) = 38. Ambas compras coinciden.",
            ],
            "criterios": [
                ["Modela las restricciones", "No identifica las dos condiciones.", "Escribe una ecuación o confunde datos.", "Plantea las dos ecuaciones con variables definidas.", "Justifica por qué cada ecuación representa una condición."],
                ["Resuelve el sistema", "Opera sin método claro.", "Aplica un método con errores de cálculo.", "Obtiene los precios correctos y verifica.", "Compara dos métodos y explica cuál conviene."],
                ["Interpreta y contrasta", "Da valores sin contexto.", "Responde sin comprobar.", "Verifica en ambas compras e interpreta.", "Evalúa si la solución tiene sentido y propone una compra nueva."],
            ],
            "referencia": "Referencia curricular: Programa curricular de Educación Secundaria (MINEDU), pp. 254-256.",
        },
    },
    {
        "id": "mat-regularidad-3-02",
        "title": "Trayectoria simulada de una pelota",
        "grade": "3",
        "tarea": "Completa una tabla de alturas, ubica el vértice de la parábola y explica qué representa en la trayectoria simulada.",
        "evidencia": "Tabla de valores, ubicación del vértice con su significado y una limitación del modelo.",
        "apoyo": "Recta de tiempo y plantilla para calcular el vértice a partir de los coeficientes.",
        "student": {
            "reto": [
                "Una pelota se lanza hacia arriba en una simulación. Su altura h, en metros, después de t segundos, se modela con h(t) = -5t² + 20t + 1. Los datos son simulados.",
            ],
            "table": {
                "headers": ["t (s)", "0", "1", "2", "3", "4"],
                "rows": [["h (m)", "1", "16", "21", "16", "1"]],
            },
            "steps": [
                "Completa y revisa la tabla: reemplaza cada valor de t en la expresión y comprueba las alturas.",
                "Ubica el punto más alto de la trayectoria. Puedes usar la tabla o la fórmula del vértice t = -b / (2a).",
                "Explica qué significan el vértice y los dos instantes en que la altura vuelve a 1 m.",
                "Señala una limitación del modelo, por ejemplo qué ocurre cuando la pelota toca el suelo.",
            ],
            "entrega": [
                "Entrega la tabla completa, el vértice con su interpretación y una frase sobre una limitación del modelo. No es necesario resolver la caída exacta al suelo.",
            ],
        },
        "teacher": {
            "proposito": "Interpreta el cambio cuadrático de una trayectoria simulada y distingue el vértice como valor máximo.",
            "evidencia": "Tabla verificada, vértice (2; 21) identificado y una limitación del modelo explicada.",
            "secuencia": [
                ("Modelado breve (10 min).", "Muestra cómo sustituir un valor de t y cómo ubicar el vértice con a = -5 y b = 20. Relaciona el signo de a con la apertura de la parábola."),
                ("Práctica en parejas (20 min).", "Una persona calcula alturas y la otra ubica el vértice en una recta. Luego comparan resultados y verifican la simetría de la tabla."),
                ("Cierre (15 min).", "Pide que expliquen por qué la altura sube y luego baja. Si confunden el vértice con un punto cualquiera, vuelve a la fórmula."),
            ],
            "respuestas": [
                "Tabla: t = 0, 1, 2, 3, 4 produce h = 1, 16, 21, 16, 1.",
                "Vértice: t = -20 / (2 · -5) = 2 s; h(2) = 21 m. Es la altura máxima.",
                "La altura vuelve a 1 m en t = 0 y t = 4. El modelo deja de describir la situación cuando la pelota toca el suelo.",
            ],
            "criterios": [
                ["Completa y representa", "Copia valores sin calcular.", "Calcula algunas alturas con error.", "Completa la tabla correctamente.", "Explica la simetría de la tabla."],
                ["Identifica el vértice", "Señala un punto cualquiera.", "Ubica el máximo con ayuda.", "Calcula el vértice e interpreta la altura máxima.", "Relaciona el vértice con los coeficientes del modelo."],
                ["Interpreta y limita el modelo", "No explica la trayectoria.", "Describe sin justificar.", "Explica el ascenso y descenso con el modelo.", "Propone una limitación pertinente del modelo."],
            ],
            "referencia": "Referencia curricular: Programa curricular de Educación Secundaria (MINEDU), pp. 257-259.",
        },
    },
    {
        "id": "mat-regularidad-3-03",
        "title": "Relación entre lado y área de un cartel",
        "grade": "3",
        "tarea": "Relaciona el lado de un cartel cuadrado con su área y resuelve el aumento de superficie propuesto.",
        "evidencia": "Expresión del área, ecuación resuelta, comprobación e interpretación de las dos superficies.",
        "apoyo": "Esquema del cuadrado con el borde agregado y un ejemplo con un lado pequeño.",
        "student": {
            "reto": [
                "Un cartel cuadrado tiene lado x. Si cada lado aumenta 2 cm, su área crece 24 cm². Los datos son simulados.",
            ],
            "table": None,
            "steps": [
                "Escribe el área del cartel original en función de x.",
                "Escribe el área del cartel ampliado con el nuevo lado (x + 2).",
                "Plantea la diferencia entre las dos áreas e iguala a 24 cm².",
                "Resuelve la ecuación, verifica el resultado y calcula ambas superficies.",
            ],
            "entrega": [
                "Entrega las dos expresiones de área, la ecuación resuelta y la comprobación. Explica cuánto mide el lado original y cómo cambia el área.",
            ],
        },
        "teacher": {
            "proposito": "Modela la relación entre el lado y el área de un cuadrado y resuelve una condición de aumento de superficie.",
            "evidencia": "Expresiones (x)² y (x + 2)², ecuación resuelta e interpretación de las áreas.",
            "secuencia": [
                ("Modelado breve (10 min).", "Dibuja el cuadrado y el borde agregado. Muestra con un lado de 3 cm cómo cambia el área al sumar 2 cm."),
                ("Práctica en parejas (20 min).", "Una persona escribe las expresiones y la otra resuelve la ecuación. Luego comprueban con un dibujo a escala."),
                ("Cierre (15 min).", "Pide que verifiquen el área ampliada restando la original. Si expanden mal el cuadrado, vuelve al producto (x + 2)(x + 2)."),
            ],
            "respuestas": [
                "Áreas: original x²; ampliada (x + 2)² = x² + 4x + 4.",
                "Ecuación: (x + 2)² - x² = 24, es decir 4x + 4 = 24, de donde x = 5 cm.",
                "Áreas: original 25 cm²; ampliada 49 cm². La diferencia es 24 cm².",
            ],
            "criterios": [
                ["Modela la relación", "No escribe el área del cuadrado.", "Escribe una sola expresión.", "Escribe las dos áreas y la diferencia.", "Relaciona el borde agregado con los términos del desarrollo."],
                ["Resuelve la ecuación", "Opera sin orden.", "Comete errores al expandir.", "Resuelve y obtiene x = 5 cm.", "Verifica con un segundo método."],
                ["Verifica e interpreta", "No comprueba.", "Verifica de forma incompleta.", "Comprueba ambas áreas e interpreta.", "Explica el efecto del aumento con un ejemplo propio."],
            ],
            "referencia": "Referencia curricular: Programa curricular de Educación Secundaria (MINEDU), pp. 257-259.",
        },
    },
    {
        "id": "mat-regularidad-3-04",
        "title": "Cortes de tela con dos incógnitas",
        "grade": "3",
        "tarea": "Traduce dos condiciones de corte de tela a un sistema de ecuaciones y calcula la longitud de cada tipo de pieza.",
        "evidencia": "Sistema planteado, solución por eliminación y verificación con las dos condiciones.",
        "apoyo": "Tabla de cortes y recordatorio del método de eliminación con un caso más simple.",
        "student": {
            "reto": [
                "En un taller se cortan dos tipos de piezas de tela, A y B. Dos pedidos usan las mismas medidas por pieza. Los datos son simulados.",
            ],
            "table": {
                "headers": ["Pedido", "Piezas A", "Piezas B", "Tela usada (m)"],
                "rows": [
                    ["Pedido 1", "5", "2", "16"],
                    ["Pedido 2", "3", "4", "18"],
                ],
            },
            "steps": [
                "Define una variable para la longitud de una pieza A y otra para una pieza B.",
                "Escribe una ecuación por pedido usando la tela usada.",
                "Resuelve el sistema por eliminación y muestra cada paso.",
                "Verifica la solución en los dos pedidos y explica qué representa.",
            ],
            "entrega": [
                "Entrega el sistema, la resolución por eliminación y la verificación en ambos pedidos. Indica cuánto mide cada tipo de pieza.",
            ],
        },
        "teacher": {
            "proposito": "Traduce dos condiciones de corte a un sistema de ecuaciones y verifica la solución en la situación del taller.",
            "evidencia": "Sistema 5x + 2y = 16 y 3x + 4y = 18 resuelto y verificado.",
            "secuencia": [
                ("Modelado breve (10 min).", "Resuelve con el grupo un sistema más simple por eliminación. Señala cómo igualar coeficientes antes de restar."),
                ("Práctica en parejas (20 min).", "Una persona multiplica para igualar coeficientes y la otra resta y despeja. Luego cambian de rol y verifican."),
                ("Cierre (15 min).", "Pide que comprueben las longitudes en los dos pedidos. Si el resultado no coincide, revisa la definición de variables."),
            ],
            "respuestas": [
                "Sistema: 5x + 2y = 16 y 3x + 4y = 18.",
                "Multiplicando la primera por 2: 10x + 4y = 32; restando: 7x = 14, x = 2 m.",
                "Luego y = 3 m. Verificación: 5(2) + 2(3) = 16 y 3(2) + 4(3) = 18.",
            ],
            "criterios": [
                ["Traduce las condiciones", "No identifica las variables.", "Plantea una ecuación incompleta.", "Escribe las dos ecuaciones y define variables.", "Explica el significado de cada coeficiente."],
                ["Resuelve y verifica", "Opera sin método.", "Aplica eliminación con errores.", "Obtiene x = 2 m e y = 3 m y verifica.", "Justifica la elección del método."],
                ["Interpreta los cortes", "No responde al contexto.", "Responde sin unidades.", "Interpreta las longitudes con unidades.", "Evalúa la coherencia con los pedidos del taller."],
            ],
            "referencia": "Referencia curricular: Programa curricular de Educación Secundaria (MINEDU), pp. 254-256.",
        },
    },
    {
        "id": "mat-regularidad-3-05",
        "title": "Análisis de una tabla de costos no lineal",
        "grade": "3",
        "tarea": "Analiza una tabla de costos, distingue el crecimiento no lineal y formula un modelo para predecir un nuevo valor.",
        "evidencia": "Tabla de diferencias, expresión cuadrática, predicción para 8 carteles y justificación de la no proporcionalidad.",
        "apoyo": "Plantilla de diferencias sucesivas y comparación con un modelo lineal de otro ejemplo.",
        "student": {
            "reto": [
                "Una imprenta escolar cobra por imprimir carteles. La tabla muestra el costo total según la cantidad. Los datos son simulados.",
            ],
            "table": {
                "headers": ["Carteles", "1", "2", "3", "4", "5"],
                "rows": [["Costo total (S/)", "4", "10", "18", "28", "40"]],
            },
            "steps": [
                "Calcula las diferencias entre costos consecutivos. Luego calcula las diferencias de esas diferencias.",
                "Decide si el costo es proporcional, lineal o cuadrático y explica por qué.",
                "Encuentra una expresión que permita calcular el costo para n carteles.",
                "Usa tu expresión para predecir el costo de 8 carteles y compara con duplicar el costo de 4.",
            ],
            "entrega": [
                "Entrega la tabla de diferencias, la decisión sobre el tipo de crecimiento, la expresión encontrada y la predicción para 8 carteles con su justificación.",
            ],
        },
        "teacher": {
            "proposito": "Distingue un crecimiento cuadrático de uno lineal a partir de diferencias y modela el costo para predecir.",
            "evidencia": "Diferencias sucesivas, expresión C = n² + 3n y predicción de S/ 88 para 8 carteles.",
            "secuencia": [
                ("Modelado breve (10 min).", "Muestra con el grupo las diferencias de una tabla lineal y luego de una cuadrática. Señala que la segunda diferencia constante indica el modelo cuadrático."),
                ("Práctica en parejas (20 min).", "Una persona calcula diferencias y la otra prueba expresiones. Luego verifican la expresión con todos los datos de la tabla."),
                ("Cierre (15 min).", "Pide que comparen el costo de 8 carteles con duplicar el de 4. Si creen que es proporcional, vuelve a las diferencias."),
            ],
            "respuestas": [
                "Diferencias: 6, 8, 10, 12. Segundas diferencias: 2, 2, 2 (constantes).",
                "El crecimiento es cuadrático: C = n² + 3n. Se verifica con n = 1, 2, 3, 4, 5.",
                "Para n = 8: C = 64 + 24 = S/ 88. Duplicar el costo de 4 (S/ 28) daría S/ 56, así que no es proporcional.",
            ],
            "criterios": [
                ["Analiza diferencias", "No calcula diferencias.", "Calcula solo las primeras diferencias.", "Calcula ambas diferencias y las interpreta.", "Relaciona la segunda diferencia constante con el término cuadrático."],
                ["Modela y predice", "No propone expresión.", "Propone un modelo que no ajusta.", "Encuentra C = n² + 3n y predice S/ 88.", "Verifica el modelo con todos los datos y extrapola con criterio."],
                ["Justifica el no lineal", "Afirma sin argumentos.", "Compara sin datos.", "Explica por qué no es proporcional.", "Contrasta con un modelo lineal y evalúa su error."],
            ],
            "referencia": "Referencia curricular: Programa curricular de Educación Secundaria (MINEDU), pp. 260-262.",
        },
    },
]


def _catalog_meta():
    data = json.loads(CATALOGO.read_text(encoding="utf-8"))
    meta = {}
    for area in data["areas"]:
        for comp in area["competencias"]:
            for grade, gdata in comp["grados"].items():
                for slot, title in gdata["actividades"].items():
                    aid = f"{area['id']}-{comp['id']}-{grade}-{slot}"
                    ficha = data.get("fichas", {}).get(aid, {})
                    meta[aid] = {
                        "area": area["nombre"],
                        "competence": comp["nombre"],
                        "paginas": comp.get("paginas", ""),
                        "grade": grade,
                        "title": title,
                        "ciclo": "VI" if grade in ("1", "2") else "VII",
                        "state": ficha.get("state", "prevista"),
                    }
    return meta


def _enrich(c, meta):
    m = meta.get(c["id"])
    if not m:
        raise SystemExit(f"Actividad sin metadatos en el catálogo: {c['id']}")
    out = dict(c)
    out["title"] = m["title"]
    out["area"] = m["area"]
    out["competence"] = m["competence"]
    out["grade"] = m["grade"]
    out["ciclo"] = m["ciclo"]
    out["paginas"] = m["paginas"]
    if not out["teacher"].get("referencia"):
        ref = "Referencia curricular: Programa curricular de Educación Secundaria (MINEDU)"
        if m["paginas"]:
            ref += f", pp. {m['paginas']}"
        out["teacher"]["referencia"] = ref + "."
    return out


def _ficha(c):
    base = f"materiales/{c['id']}"
    return {
        "state": "lista",
        "tarea": c["tarea"],
        "evidencia": c["evidencia"],
        "apoyo": c["apoyo"],
        "archivos": {
            "estudiante": {
                "docx": f"{base}/estudiante.docx",
                "pdf": f"{base}/estudiante.pdf",
            },
            "docente": {
                "docx": f"{base}/docente.docx",
                "pdf": f"{base}/docente.pdf",
            },
        },
    }


def _shade(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hexcolor)
    tcPr.append(shd)


def _para(doc, text="", size=10, bold=False):
    p = doc.add_paragraph()
    r = p.add_run(text)
    r.font.size = Pt(size)
    r.bold = bold
    return p


def _table(doc, headers, rows, first_col_bold=False, font=9):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = "Table Grid"
    for i, h in enumerate(headers):
        c = t.rows[0].cells[i]
        c.text = ""
        r = c.paragraphs[0].add_run(str(h))
        r.bold = True
        r.font.size = Pt(font)
        _shade(c, "EAF4F7")
    for row in rows:
        cells = t.add_row().cells
        for i, val in enumerate(row):
            cells[i].text = ""
            r = cells[i].paragraphs[0].add_run(str(val))
            r.font.size = Pt(font)
            if first_col_bold and i == 0:
                r.bold = True
    return t


def _base_doc():
    doc = Document()
    st = doc.styles["Normal"]
    st.font.name = "Calibri"
    st.font.size = Pt(10.5)
    return doc


def _header_block(doc, c, role):
    if LOGO.exists():
        p = doc.add_paragraph()
        p.add_run().add_picture(str(LOGO), width=Inches(0.45))
    _para(doc, "I.E. José Carlos Mariátegui", 10, True)
    _para(doc, "Socchabamba – Ayabaca", 10)
    doc.add_paragraph(c["title"], style="Title")
    _para(doc, f"{c['area']} · {c['grade']}.º de secundaria · Ciclo {c['ciclo']} · {YEAR}", 10)
    _para(doc, c["competence"], 10)
    _para(doc, role, 10)


def _footer(doc, c):
    fp = doc.sections[0].footer.paragraphs[0]
    fp.text = f"EA. Enseñanza Aprendizaje · {c['id']}"
    for r in fp.runs:
        r.font.size = Pt(8)
        r.font.color.rgb = RGBColor(0x58, 0x71, 0x7B)


def build_student_docx(c):
    doc = _base_doc()
    _header_block(doc, c, f"Estudiantes · Ficha de trabajo · {MINUTES} minutos")
    doc.add_heading("El reto", level=1)
    for para in c["student"]["reto"]:
        doc.add_paragraph(para)
    table = c["student"].get("table")
    if table:
        _table(doc, table["headers"], table["rows"], font=9)
    doc.add_heading("Qué vas a hacer", level=1)
    for i, step in enumerate(c["student"]["steps"], 1):
        doc.add_paragraph(f"{i}. {step}")
    doc.add_heading("Tu entrega", level=1)
    for para in c["student"]["entrega"]:
        doc.add_paragraph(para)
    _footer(doc, c)
    out = MAT / c["id"] / "estudiante.docx"
    out.parent.mkdir(parents=True, exist_ok=True)
    doc.save(out)
    return out


def build_teacher_docx(c):
    doc = _base_doc()
    _header_block(doc, c, f"Docentes · Guía con rúbrica · {MINUTES} minutos")
    doc.add_heading("Propósito y evidencia", level=1)
    doc.add_paragraph(c["teacher"]["proposito"])
    doc.add_paragraph(c["teacher"]["evidencia"])
    doc.add_heading("Secuencia y apoyos", level=1)
    for title, text in c["teacher"]["secuencia"]:
        p = doc.add_paragraph()
        p.add_run(title).bold = True
        doc.add_paragraph(text)
    doc.add_heading("Respuestas de referencia", level=1)
    for para in c["teacher"]["respuestas"]:
        doc.add_paragraph(para)
    doc.add_heading("Rúbrica de la actividad", level=1)
    headers = ["Criterio", "C – En inicio", "B – En proceso", "A – Logro esperado", "AD – Destacado"]
    _table(doc, headers, c["teacher"]["criterios"], first_col_bold=True, font=8)
    ref = doc.add_paragraph(c["teacher"]["referencia"])
    for r in ref.runs:
        r.font.size = Pt(9)
    _footer(doc, c)
    out = MAT / c["id"] / "docente.docx"
    out.parent.mkdir(parents=True, exist_ok=True)
    doc.save(out)
    return out


def _pdf_styles():
    ss = getSampleStyleSheet()
    return {
        "title": ParagraphStyle("t", parent=ss["Title"], fontSize=20, leading=24,
                                textColor=colors.HexColor("#103d4d"), spaceAfter=6),
        "meta": ParagraphStyle("m", parent=ss["Normal"], fontSize=9, leading=12,
                               textColor=colors.HexColor("#58717b")),
        "h1": ParagraphStyle("h", parent=ss["Heading1"], fontSize=14, leading=18,
                             textColor=colors.HexColor("#0f697f"), spaceBefore=10, spaceAfter=4),
        "body": ParagraphStyle("b", parent=ss["Normal"], fontSize=10, leading=14,
                               textColor=colors.HexColor("#1f2d33")),
        "cell": ParagraphStyle("c", parent=ss["Normal"], fontSize=8.5, leading=11),
        "cellh": ParagraphStyle("ch", parent=ss["Normal"], fontSize=8.5, leading=11,
                                fontName="Helvetica-Bold"),
    }


def _pdf_common(c, role, s):
    f = []
    if LOGO.exists():
        f.append(Image(str(LOGO), width=1.1 * cm, height=1.35 * cm))
    f.append(Paragraph("<b>I.E. José Carlos Mariátegui</b>", s["meta"]))
    f.append(Paragraph("Socchabamba – Ayabaca", s["meta"]))
    f.append(Spacer(1, 4))
    f.append(Paragraph(escape(c["title"]), s["title"]))
    f.append(Paragraph(escape(f"{c['area']} · {c['grade']}.º de secundaria · Ciclo {c['ciclo']} · {YEAR}"), s["meta"]))
    f.append(Paragraph(escape(c["competence"]), s["meta"]))
    f.append(Paragraph(escape(role), s["meta"]))
    return f


def _pdf_table(headers, rows, s, widths=None):
    data = [[Paragraph(escape(str(h)), s["cellh"]) for h in headers]]
    for row in rows:
        data.append([Paragraph(escape(str(v)), s["cell"]) for v in row])
    t = Table(data, colWidths=widths, repeatRows=1)
    t.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#c9d6dc")),
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#EAF4F7")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 3),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]))
    return t


def _make_footer(aid):
    def _f(canvas, doc):
        canvas.saveState()
        canvas.setFont("Helvetica", 8)
        canvas.setFillColor(colors.HexColor("#58717b"))
        canvas.drawString(2 * cm, 1.2 * cm, f"EA. Enseñanza Aprendizaje · {aid}")
        canvas.restoreState()
    return _f


def build_student_pdf(c):
    s = _pdf_styles()
    f = _pdf_common(c, f"Estudiantes · Ficha de trabajo · {MINUTES} minutos", s)
    f.append(Spacer(1, 6))
    f.append(Paragraph("El reto", s["h1"]))
    for para in c["student"]["reto"]:
        f.append(Paragraph(escape(para), s["body"]))
    table = c["student"].get("table")
    if table:
        f.append(Spacer(1, 4))
        f.append(_pdf_table(table["headers"], table["rows"], s))
    f.append(Paragraph("Qué vas a hacer", s["h1"]))
    for i, step in enumerate(c["student"]["steps"], 1):
        f.append(Paragraph(f"{i}. {escape(step)}", s["body"]))
    f.append(Paragraph("Tu entrega", s["h1"]))
    for para in c["student"]["entrega"]:
        f.append(Paragraph(escape(para), s["body"]))
    out = MAT / c["id"] / "estudiante.pdf"
    out.parent.mkdir(parents=True, exist_ok=True)
    doc = SimpleDocTemplate(str(out), pagesize=A4, leftMargin=2 * cm, rightMargin=2 * cm,
                            topMargin=1.8 * cm, bottomMargin=2 * cm,
                            title=c["title"], author="I.E. José Carlos Mariátegui")
    doc.build(f, onFirstPage=_make_footer(c["id"]), onLaterPages=_make_footer(c["id"]))
    return out


def build_teacher_pdf(c):
    s = _pdf_styles()
    f = _pdf_common(c, f"Docentes · Guía con rúbrica · {MINUTES} minutos", s)
    f.append(Paragraph("Propósito y evidencia", s["h1"]))
    f.append(Paragraph(escape(c["teacher"]["proposito"]), s["body"]))
    f.append(Paragraph(escape(c["teacher"]["evidencia"]), s["body"]))
    f.append(Paragraph("Secuencia y apoyos", s["h1"]))
    for title, text in c["teacher"]["secuencia"]:
        f.append(Paragraph(f"<b>{escape(title)}</b> {escape(text)}", s["body"]))
    f.append(Paragraph("Respuestas de referencia", s["h1"]))
    for para in c["teacher"]["respuestas"]:
        f.append(Paragraph(escape(para), s["body"]))
    f.append(Paragraph("Rúbrica de la actividad", s["h1"]))
    headers = ["Criterio", "C – En inicio", "B – En proceso", "A – Logro esperado", "AD – Destacado"]
    widths = [3.2 * cm, 3.4 * cm, 3.4 * cm, 3.5 * cm, 3.5 * cm]
    f.append(_pdf_table(headers, c["teacher"]["criterios"], s, widths=widths))
    f.append(Spacer(1, 6))
    f.append(Paragraph(escape(c["teacher"]["referencia"]), s["meta"]))
    out = MAT / c["id"] / "docente.pdf"
    out.parent.mkdir(parents=True, exist_ok=True)
    doc = SimpleDocTemplate(str(out), pagesize=A4, leftMargin=2 * cm, rightMargin=2 * cm,
                            topMargin=1.8 * cm, bottomMargin=2 * cm,
                            title=c["title"], author="I.E. José Carlos Mariátegui")
    doc.build(f, onFirstPage=_make_footer(c["id"]), onLaterPages=_make_footer(c["id"]))
    return out


def main(argv):
    meta = _catalog_meta()
    usar_faltantes = "--faltantes" in argv
    argv = [a for a in argv if a != "--faltantes"]
    if usar_faltantes:
        entries = list(construir_auto(meta, {c["id"] for c in CONTENIDO_NUEVO}).values())
    else:
        entries = list(CONTENIDO_NUEVO)
    if argv:
        exactos = {a for a in argv if not a.endswith("*")}
        prefijos = tuple(a[:-1] for a in argv if a.endswith("*"))
        entries = [
            c
            for c in entries
            if c["id"] in exactos or (prefijos and c["id"].startswith(prefijos))
        ]
    if not entries:
        raise SystemExit("No hay actividades que coincidan con los ids indicados.")

    fichas = {}
    for c in entries:
        c = _enrich(c, meta)
        paths = [
            build_student_docx(c),
            build_student_pdf(c),
            build_teacher_docx(c),
            build_teacher_pdf(c),
        ]
        for p in paths:
            print(p.relative_to(ROOT))
        fichas[c["id"]] = _ficha(c)

    NUEVAS_FICHAS.write_text(
        json.dumps(fichas, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"Actividades generadas: {len(entries)}")
    print(f"Fichas escritas en: {NUEVAS_FICHAS.relative_to(ROOT)}")


if __name__ == "__main__":
    main(sys.argv[1:])
