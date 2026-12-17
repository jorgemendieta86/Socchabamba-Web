# -*- coding: utf-8 -*-
"""Genera las fichas estudiante y guías docentes (DOCX y PDF) del catálogo EA.

Uso:
    python aprendizaje/ea/_tools/generar_material.py --todos

Los contenidos viven en CONTENIDO. Cada actividad produce cuatro archivos en
aprendizaje/ea/materiales/<id>/: estudiante.docx, estudiante.pdf,
docente.docx y docente.pdf.
"""
import argparse
import json
import os
import re
import sys
import time
from pathlib import Path
from xml.sax.saxutils import escape

from docx import Document
from docx.shared import Pt, Inches, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, PageBreak
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
MAT = ROOT / "aprendizaje" / "ea" / "materiales"
LOGO = ROOT / "img" / "logo.png"
CATALOGO = HERE / "catalogo.json"
NUEVAS_FICHAS = HERE / "nuevas_fichas.json"
FICHAS_MANUALES = HERE / "fichas_manuales.json"
CASOS = HERE / "casos_contextualizados.json"
RECURSOS = HERE / "recursos.json"
EA_ROOT = ROOT / "aprendizaje" / "ea"
YEAR = 2027
MINUTES = 45

from plantillas import CONTENIDO as CONTENIDO_NUEVO  # noqa: E402
from desarrollo import ampliar, construir_casos, desarrollar_caso  # noqa: E402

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
                        "desempeno": gdata["desempeno"],
                        "grade": grade,
                        "title": title,
                        "ciclo": "VI" if grade in ("1", "2") else "VII",
                        "state": ficha.get("state", "prevista"),
                        "externos": ficha.get("externos"),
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
        "imagen": c.get("imagen"),
        "externos": c.get("externos"),
    }


def _minutos(c):
    blocks = [re.search(r"(\d+)\s+min", title) for title, _ in c['teacher']['secuencia']]
    return sum(int(block[1]) for block in blocks if block) or MINUTES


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
    t.rows[0]._tr.get_or_add_trPr().append(OxmlElement("w:tblHeader"))
    for i, h in enumerate(headers):
        c = t.rows[0].cells[i]
        c.text = ""
        r = c.paragraphs[0].add_run(str(h))
        r.bold = True
        r.font.size = Pt(font)
        _shade(c, "EAF4F7")
    for row in rows:
        table_row = t.add_row()
        table_row._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
        cells = table_row.cells
        for i, val in enumerate(row):
            cells[i].text = ""
            r = cells[i].paragraphs[0].add_run(str(val))
            r.font.size = Pt(font)
            if first_col_bold and i == 0:
                r.bold = True
    return t


def _base_doc():
    doc = Document()
    section = doc.sections[0]
    section.page_width, section.page_height = Cm(21), Cm(29.7)
    section.left_margin = section.right_margin = Cm(2)
    section.top_margin, section.bottom_margin = Cm(1.8), Cm(2)
    st = doc.styles["Normal"]
    st.font.name = "Calibri"
    st.font.size = Pt(10.5)
    st.paragraph_format.space_after = Pt(4)
    st.paragraph_format.line_spacing = 1.05
    title = doc.styles["Title"]
    title.font.size = Pt(22)
    heading = doc.styles["Heading 1"]
    heading.font.size = Pt(14)
    heading.font.color.rgb = RGBColor(0x0f, 0x69, 0x7f)
    heading.paragraph_format.space_before = Pt(9)
    heading.paragraph_format.space_after = Pt(3)
    return doc


def _header_block(doc, c, role):
    doc.core_properties.title = c["title"]
    doc.core_properties.author = "I.E. José Carlos Mariátegui"
    doc.core_properties.subject = c["competence"]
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


def _student_blocks(c):
    data = c['student']
    yield 'El reto', data['reto'], data.get('table')
    yield 'Un ejemplo para empezar', data['orientacion'], None
    yield 'Qué vas a hacer', [f'{i}. {step}' for i, step in enumerate(data['steps'], 1)], None
    yield 'Tu entrega', data['entrega'], None
    yield 'Práctica adicional', data['transferencia'], None
    yield 'Antes de entregar', data['autoverificacion'], None


def _teacher_blocks(c):
    data = c['teacher']
    yield 'Propósito y evidencia', [data['proposito'], data['evidencia']], None
    yield 'Situación para trabajar', c['student']['reto'], None
    yield 'Modelado antes de la tarea', data['orientacion'], None
    yield 'Secuencia de trabajo', [f'{title.rstrip(".")}. {step}' for title, step in data['secuencia']], None
    yield 'Respuestas de referencia', data['respuestas'], None
    yield 'Rúbrica de la actividad', [], {'headers': RUBRICA, 'rows': data['criterios']}
    yield 'Retroalimentación y apoyos', data['retroalimentacion'], None


RUBRICA = ['Criterio', 'C · En inicio', 'B · En proceso', 'A · Logro esperado', 'AD · Destacado']


def _docx_hyperlink(paragraph, text, url):
    part = paragraph.part
    r_id = part.relate_to(
        url,
        "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink",
        is_external=True,
    )
    hyperlink = OxmlElement("w:hyperlink")
    hyperlink.set(qn("r:id"), r_id)
    run = OxmlElement("w:r")
    r_pr = OxmlElement("w:rPr")
    color = OxmlElement("w:color")
    color.set(qn("w:val"), "0F697F")
    r_pr.append(color)
    underline = OxmlElement("w:u")
    underline.set(qn("w:val"), "single")
    r_pr.append(underline)
    size = OxmlElement("w:sz")
    size.set(qn("w:val"), "18")
    r_pr.append(size)
    run.append(r_pr)
    text_node = OxmlElement("w:t")
    text_node.text = text
    run.append(text_node)
    hyperlink.append(run)
    paragraph._p.append(hyperlink)


def _docx_image(doc, c):
    image = c.get("imagen") or {}
    path = EA_ROOT / image.get("png", "")
    if not path.is_file():
        return
    paragraph = doc.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    shape = paragraph.add_run().add_picture(str(path), width=Cm(15.6))
    shape._inline.docPr.set("descr", image.get("alt", c["title"]))
    shape._inline.docPr.set("title", c["title"])


def _add_docx_links(doc, c):
    links = c.get("externos") or []
    if not links:
        return
    doc.add_heading("Enlaces de interés", level=1)
    for link in links:
        paragraph = doc.add_paragraph()
        _docx_hyperlink(paragraph, link["titulo"], link["url"])
        detail = paragraph.add_run(
            f' · {link["tipo"]} · {link["autor"]} ({link["anioOriginal"]})'
        )
        detail.font.size = Pt(9)
        url_paragraph = doc.add_paragraph()
        prefix = url_paragraph.add_run("Enlace: ")
        prefix.font.size = Pt(8)
        _docx_hyperlink(url_paragraph, link["url"], link["url"])
    fechas = sorted({link.get("verificadoEl", "") for link in links if link.get("verificadoEl")})
    if fechas:
        fecha = fechas[-1].split("-")
        _para(doc, f"Enlaces revisados el {fecha[2]}/{fecha[1]}/{fecha[0]}.", size=8)


def _write_docx(c, root, aud, label, blocks):
    doc = _base_doc()
    _header_block(doc, c, f'{label} · {_minutos(c)} minutos')
    _docx_image(doc, c)
    for head, texts, table in blocks:
        heading = doc.add_heading(head, level=1)
        if head == 'Rúbrica de la actividad':
            heading.paragraph_format.page_break_before = True
        for value in texts:
            doc.add_paragraph(value)
        if table:
            _table(doc, table['headers'], table['rows'], first_col_bold=head.startswith('Rúbrica'))
    if aud == 'docente':
        _para(doc, c['teacher']['referencia'], size=9)
    _add_docx_links(doc, c)
    _footer(doc, c)
    out = root / c['id'] / f'{aud}.docx'
    out.parent.mkdir(parents=True, exist_ok=True)
    doc.save(out)
    return out


def _pdf_fonts():
    paths = (
        ('C:/Windows/Fonts/arial.ttf', 'C:/Windows/Fonts/arialbd.ttf'),
        ('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'),
    )
    for regular, bold in paths:
        if Path(regular).is_file() and Path(bold).is_file():
            pdfmetrics.registerFont(TTFont('EA Regular', regular))
            pdfmetrics.registerFont(TTFont('EA Bold', bold))
            pdfmetrics.registerFontFamily('EA Regular', normal='EA Regular', bold='EA Bold')
            return 'EA Regular', 'EA Bold'
    return 'Helvetica', 'Helvetica-Bold'


def _pdf_styles(regular, bold):
    ss = getSampleStyleSheet()
    return {
        "title": ParagraphStyle("t", parent=ss["Title"], fontSize=20, leading=24,
                                fontName=bold, alignment=0, textColor=colors.HexColor("#103d4d"), spaceAfter=6),
        "meta": ParagraphStyle("m", parent=ss["Normal"], fontSize=9, leading=12,
                               fontName=regular, textColor=colors.HexColor("#58717b")),
        "h1": ParagraphStyle("h", parent=ss["Heading1"], fontSize=14, leading=18,
                             fontName=bold, textColor=colors.HexColor("#0f697f"), spaceBefore=10, spaceAfter=4, keepWithNext=True),
        "body": ParagraphStyle("b", parent=ss["Normal"], fontSize=10, leading=14,
                               fontName=regular, spaceAfter=4, textColor=colors.HexColor("#1f2d33")),
        "cell": ParagraphStyle("c", parent=ss["Normal"], fontSize=8.5, leading=11, fontName=regular),
        "cellh": ParagraphStyle("ch", parent=ss["Normal"], fontSize=8.5, leading=11,
                                fontName=bold),
    }


def _pdf_common(c, role, s):
    f = []
    if LOGO.exists():
        logo = Image(str(LOGO), width=1.1 * cm, height=1.35 * cm, kind='proportional')
        logo.hAlign = 'LEFT'
        f.append(logo)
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


def _pdf_image(f, c):
    image = c.get("imagen") or {}
    path = EA_ROOT / image.get("png", "")
    if not path.is_file():
        return
    width = 17 * cm
    height = width * 9 / 16
    f.append(Spacer(1, 4))
    f.append(Image(str(path), width=width, height=height))
    f.append(Spacer(1, 8))


def _add_pdf_links(f, c, s):
    links = c.get("externos") or []
    if not links:
        return
    f.append(Spacer(1, 6))
    f.append(Paragraph("Enlaces de interés", s["h1"]))
    for link in links:
        url = escape(link["url"])
        href = escape(link["url"], {'"': '&quot;'})
        title = escape(link["titulo"])
        detail = escape(f'{link["tipo"]} · {link["autor"]} ({link["anioOriginal"]})')
        f.append(Paragraph(
            f'<link href="{href}" color="#0f697f"><u>{title}</u></link> · {detail}',
            s["body"],
        ))
        f.append(Paragraph(
            f'<link href="{href}" color="#58717b"><font size="8">{url}</font></link>',
            s["meta"],
        ))
    fechas = sorted({link.get("verificadoEl", "") for link in links if link.get("verificadoEl")})
    if fechas:
        fecha = fechas[-1].split("-")
        f.append(Paragraph(
            escape(f"Enlaces revisados el {fecha[2]}/{fecha[1]}/{fecha[0]}."),
            s["meta"],
        ))


def _pdf_flowables(c, aud, label, blocks, s):
    f = _pdf_common(c, f'{label} · {_minutos(c)} minutos', s)
    _pdf_image(f, c)
    for head, texts, table in blocks:
        if head == 'Rúbrica de la actividad':
            f.append(PageBreak())
        f.append(Paragraph(escape(head), s['h1']))
        f.extend(Paragraph(escape(value), s['body']) for value in texts)
        if table:
            widths = [3.1 * cm, 3.3 * cm, 3.3 * cm, 3.3 * cm, 3.4 * cm] if head.startswith('Rúbrica') else None
            f.append(_pdf_table(table['headers'], table['rows'], s, widths=widths))
    if aud == 'docente':
        f.append(Spacer(1, 6))
        f.append(Paragraph(escape(c['teacher']['referencia']), s['meta']))
    _add_pdf_links(f, c, s)
    return f


def _write_pdf(c, root, aud, label, blocks, s):
    out = root / c['id'] / f'{aud}.pdf'
    out.parent.mkdir(parents=True, exist_ok=True)
    tmp = out.with_name(f'.{out.stem}.{os.getpid()}.tmp.pdf')
    last_error = None
    for attempt in range(8):
        try:
            doc = SimpleDocTemplate(str(tmp), pagesize=A4, leftMargin=2 * cm, rightMargin=2 * cm,
                                    topMargin=1.8 * cm, bottomMargin=2 * cm,
                                    title=c["title"], author="I.E. José Carlos Mariátegui")
            doc.build(_pdf_flowables(c, aud, label, blocks, s),
                      onFirstPage=_make_footer(c["id"]), onLaterPages=_make_footer(c["id"]))
            os.replace(tmp, out)
            return out
        except OSError as exc:
            last_error = exc
            try:
                tmp.unlink(missing_ok=True)
            except OSError:
                pass
            time.sleep(0.4 * (attempt + 1))
    raise last_error


def main(argv):
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument('--todos', action='store_true')
    group.add_argument('--faltantes', action='store_true')
    parser.add_argument('--destino', type=Path, default=MAT)
    parser.add_argument('--referencias', type=Path, default=NUEVAS_FICHAS)
    parser.add_argument('ids', nargs='*')
    args = parser.parse_args(argv)
    meta = _catalog_meta()
    if not RECURSOS.is_file():
        raise SystemExit('Falta recursos.json. Ejecuta primero generar_recursos.py y generar_imagenes.py.')
    recursos = json.loads(RECURSOS.read_text(encoding='utf-8'))
    manuales = json.loads(FICHAS_MANUALES.read_text(encoding='utf-8'))
    contenidos = {c['id']: c for c in [*CONTENIDO, *CONTENIDO_NUEVO, *manuales]}
    casos = construir_casos(CASOS)
    selected = list(meta) if args.todos or args.faltantes or args.ids else [c['id'] for c in CONTENIDO_NUEVO]
    if args.faltantes:
        selected = [aid for aid in selected if meta[aid]['state'] != 'lista']
    if args.ids:
        exact = {a for a in args.ids if not a.endswith('*')}
        prefixes = tuple(a[:-1] for a in args.ids if a.endswith('*'))
        selected = [aid for aid in selected if aid in exact or aid.startswith(prefixes)]
    if not selected:
        raise SystemExit('No hay actividades que coincidan con los identificadores indicados.')
    missing = [aid for aid in selected if aid not in contenidos and aid not in casos]
    if missing:
        raise SystemExit(f'Actividades sin contenido específico: {", ".join(missing)}')

    fichas = {}
    styles = _pdf_styles(*_pdf_fonts())
    for aid in selected:
        rec = recursos.get(aid)
        if not rec:
            raise SystemExit(f'Actividad sin recursos definidos en recursos.json: {aid}')
        base = contenidos.get(aid) or desarrollar_caso(aid, meta[aid], casos[aid])
        c = ampliar(_enrich(base, meta))
        c['imagen'] = rec['imagen']
        c['externos'] = rec['externos']
        for aud, label, items in [('estudiante', 'Estudiantes · Ficha de trabajo', _student_blocks(c)),
                                  ('docente', 'Docentes · Guía con rúbrica', _teacher_blocks(c))]:
            blocks = tuple(items)
            _write_docx(c, args.destino, aud, label, blocks)
            _write_pdf(c, args.destino, aud, label, blocks, styles)
        fichas[aid] = _ficha(c)

    args.referencias.parent.mkdir(parents=True, exist_ok=True)
    args.referencias.write_text(
        json.dumps(fichas, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f'Actividades generadas: {len(selected)}')
    print(f'Fichas escritas en: {args.referencias}')


if __name__ == "__main__":
    main(sys.argv[1:])
