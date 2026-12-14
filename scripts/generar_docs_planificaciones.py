#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Genera los 24 DOCX con la estructura institucional de los PDFs modelo."""

import sys
from pathlib import Path

from docx import Document
from docx.enum.section import WD_ORIENT
from docx.enum.table import WD_ALIGN_VERTICAL
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt
from docx.opc.constants import RELATIONSHIP_TYPE as RT
from docx.opc.packuri import PackURI
from docx.parts.numbering import NumberingPart

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))

from contenido_ampliado import (  # noqa: E402
    CONTEXTOS,
    EJEMPLOS_CLASE,
    EVALUACIONES,
    NEE_AJUSTES_FASE,
)
from datos_planificaciones import (  # noqa: E402
    BIBLIO,
    DESTREZAS,
    META,
    NEE,
    PLANES,
)

TEMPLATE = ROOT / "Formato PLAN DE CLASE 8vo.docx"
OUT = ROOT / "documentos"

FONT_BODY = "Calibri"
FONT_HEADER = "Times New Roman"
SIZE_BODY = 11
SIZE_LABEL = 11
SIZE_HEADER = 14
SIZE_SECONDARY = 9
ALLOWED_FONTS = {FONT_BODY, FONT_HEADER}
ALLOWED_SIZES = {9, 11, 14}

BIBLIO_GENERAL = [
    (
        "Guía de adaptación curricular: Educación, M.D. (2013). "
        "Guía de adaptaciones curriculares."
        "\nhttps://educacion.gob.ec/wpcontent/uploads/downloads/2019/05/"
        "Guia-de-adaptaciones-curriculares-para-educacion-inclusiva.pdf"
    ),
    (
        "Ministerio de Educación del Ecuador. (2023). Orientaciones para el inicio "
        "del año escolar para el régimen Costa-Galápagos 2023–2024."
        "\nhttps://recursos.educacion.gob.ec/wp-content/uploads/2023/05/"
        "orientaciones-inicio-escolar-costa-galapagos.pdf"
    ),
]

CURRICULO_BGU = (
    "Ministerio de Educación del Ecuador. (2025). Currículo priorizado de "
    "Bachillerato con énfasis en competencias comunicacionales, matemáticas, "
    "digitales y socioemocionales."
    "\nhttps://educacion.gob.ec/wp-content/uploads/downloads/2025/08/"
    "Curriculo-Priorizado-Bachillerato.pdf"
)

CURRICULO_EGB = (
    "Ministerio de Educación del Ecuador. (2025). Currículo priorizado con énfasis "
    "en competencias comunicacionales, matemáticas, digitales y "
    "socioemocionales."
)


def clear_cell(cell) -> None:
    for paragraph in list(cell.paragraphs):
        if len(cell.paragraphs) == 1:
            paragraph.text = ""
            break
        paragraph._element.getparent().remove(paragraph._element)
    if not cell.paragraphs:
        cell.add_paragraph()


def set_font(run, size=SIZE_BODY, bold=False, italic=False,
             font_name=FONT_BODY) -> None:
    run.font.name = font_name
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic


def write_paragraph(cell, text="", *, size=SIZE_BODY, bold=False,
                    italic=False, align=WD_ALIGN_PARAGRAPH.LEFT,
                    font_name=FONT_BODY) -> None:
    clear_cell(cell)
    paragraph = cell.paragraphs[0]
    paragraph.alignment = align
    paragraph.paragraph_format.space_before = Pt(0)
    paragraph.paragraph_format.space_after = Pt(0)
    paragraph.paragraph_format.line_spacing = 1.0
    run = paragraph.add_run(str(text))
    set_font(run, size, bold, italic, font_name)
    cell.vertical_alignment = WD_ALIGN_VERTICAL.TOP


def write_label(cell, label: str) -> None:
    write_paragraph(
        cell,
        label,
        size=SIZE_LABEL,
        bold=True,
        align=WD_ALIGN_PARAGRAPH.LEFT,
    )


def write_rich_paragraph(cell, segments) -> None:
    clear_cell(cell)
    paragraph = cell.paragraphs[0]
    paragraph.alignment = WD_ALIGN_PARAGRAPH.LEFT
    paragraph.paragraph_format.space_before = Pt(0)
    paragraph.paragraph_format.space_after = Pt(0)
    paragraph.paragraph_format.line_spacing = 1.0
    for segment in segments:
        text = segment["text"]
        run = paragraph.add_run(text)
        set_font(
            run,
            segment.get("size", SIZE_BODY),
            segment.get("bold", False),
            segment.get("italic", False),
            segment.get("font", FONT_BODY),
        )


def write_bullets(cell, items, level=0, clear=True) -> None:
    if clear:
        clear_cell(cell)
    for index, item in enumerate(items):
        paragraph = (
            cell.paragraphs[0]
            if clear and index == 0
            else cell.add_paragraph()
        )
        apply_numbering(paragraph, 2 if level > 0 else 1, 0)
        paragraph.paragraph_format.left_indent = Cm(0.45 if level == 0 else 0.9)
        paragraph.paragraph_format.first_line_indent = Cm(-0.25)
        paragraph.paragraph_format.space_before = Pt(0)
        paragraph.paragraph_format.space_after = Pt(0)
        paragraph.paragraph_format.line_spacing = 1.0
        run = paragraph.add_run("• ")
        set_font(run, SIZE_BODY)
        run = paragraph.add_run(f"{index + 1}. ")
        set_font(run, SIZE_BODY)
        run = paragraph.add_run(str(item))
        set_font(run, SIZE_BODY)


def write_numbered_items(cell, items, clear=True) -> None:
    if clear:
        clear_cell(cell)
    for index, item in enumerate(items):
        paragraph = (
            cell.paragraphs[0]
            if clear and index == 0
            else cell.add_paragraph()
        )
        apply_numbering(paragraph, 3, 0)
        paragraph.paragraph_format.left_indent = Cm(0.55)
        paragraph.paragraph_format.first_line_indent = Cm(-0.25)
        paragraph.paragraph_format.space_before = Pt(0)
        paragraph.paragraph_format.space_after = Pt(0)
        run = paragraph.add_run(str(item))
        set_font(run, SIZE_BODY)


def top_left_cells(table):
    result = {}
    seen = set()
    for ri, row in enumerate(table.rows):
        for ci, cell in enumerate(row.cells):
            key = id(cell._tc)
            if key not in seen:
                seen.add(key)
                result[(ri, ci)] = cell
    return result


def format_grade(grade):
    ordinal = grade.split()[0]
    course = grade[len(ordinal):].strip()
    mapping = {
        "1ero": "1",
        "2do": "2",
        "3ero": "3",
        "10mo": "10",
    }
    number = mapping.get(ordinal, ordinal)
    suffix = {
        "1ero": "er",
        "2do": "do",
        "3ero": "er",
        "10mo": "mo",
    }.get(ordinal, "")
    return number, suffix, course


def write_grade(cell, grade, parallel):
    clear_cell(cell)
    number, suffix, course = format_grade(grade)
    paragraph = cell.paragraphs[0]
    paragraph.paragraph_format.space_before = Pt(0)
    paragraph.paragraph_format.space_after = Pt(0)
    run = paragraph.add_run("Grado:\n")
    set_font(run, SIZE_BODY, True)
    run = paragraph.add_run(number)
    set_font(run, SIZE_BODY)
    if suffix:
        run = paragraph.add_run(suffix)
        set_font(run, SIZE_BODY)
        run.font.superscript = True
    run = paragraph.add_run(f" {course}")
    set_font(run, SIZE_BODY)
    run = paragraph.add_run(f"\nParalelo:\n{parallel}")
    set_font(run, SIZE_BODY)


def set_header_fonts(doc):
    for run in doc.paragraphs:
        pass


def add_checklist_table(cell, criteria) -> None:
    table = cell.add_table(rows=1, cols=4)
    table.autofit = False
    table.columns[0].width = Cm(7.2)
    table.columns[1].width = Cm(1.5)
    table.columns[2].width = Cm(2)
    table.columns[3].width = Cm(1.5)
    headers = ("CRITERIO", "SI", "EN PROCESO", "NO")
    for ci, header in enumerate(headers):
        cellh = table.cell(0, ci)
        write_label(cellh, header)
        cellh.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
        set_repeat_header(table.rows[0])
    for criterion in criteria:
        cells = table.add_row().cells
        write_paragraph(cells[0], criterion, size=SIZE_SECONDARY)
        for ci in range(1, 4):
            write_paragraph(cells[ci], "☐", size=SIZE_SECONDARY,
                            align=WD_ALIGN_PARAGRAPH.CENTER)
 

def ensure_numbering(doc) -> None:
    try:
        doc.part.numbering_part
        return
    except (KeyError, NotImplementedError):
        pass
    numbering = OxmlElement("w:numbering")
    for abstract_id, fmt, level_text in ((1, "bullet", "•"), (2, "bullet", "–"),
                                         (3, "decimal", "%1.")):
        abstract = OxmlElement("w:abstractNum")
        abstract.set(qn("w:abstractNumId"), str(abstract_id))
        level = OxmlElement("w:lvl")
        level.set(qn("w:ilvl"), "0")
        start = OxmlElement("w:start")
        start.set(qn("w:val"), "1")
        level.append(start)
        num_fmt = OxmlElement("w:numFmt")
        num_fmt.set(qn("w:val"), fmt)
        level.append(num_fmt)
        text = OxmlElement("w:lvlText")
        text.set(qn("w:val"), level_text)
        level.append(text)
        ppr = OxmlElement("w:pPr")
        tabs = OxmlElement("w:tabs")
        tab = OxmlElement("w:tab")
        tab.set(qn("w:val"), "num")
        tab.set(qn("w:pos"), "720")
        tabs.append(tab)
        ppr.append(tabs)
        ind = OxmlElement("w:ind")
        ind.set(qn("w:left"), "720")
        ind.set(qn("w:hanging"), "360")
        ppr.append(ind)
        level.append(ppr)
        abstract.append(level)
        numbering.append(abstract)
    for num_id, abstract_id in ((1, 1), (2, 2), (3, 3)):
        num = OxmlElement("w:num")
        num.set(qn("w:numId"), str(num_id))
        abstract_ref = OxmlElement("w:abstractNumId")
        abstract_ref.set(qn("w:val"), str(abstract_id))
        num.append(abstract_ref)
        numbering.append(num)
    part = NumberingPart(
        PackURI("/word/numbering.xml"),
        "application/vnd.openxmlformats-officedocument.wordprocessingml.numbering+xml",
        numbering,
        doc.part.package,
    )
    doc.part.relate_to(part, RT.NUMBERING)


def apply_numbering(paragraph, num_id, ilvl=0) -> None:
    return


def set_repeat_header(row) -> None:
    tr_pr = row._tr.get_or_add_trPr()
    header = OxmlElement("w:tblHeader")
    header.set(qn("w:val"), "true")
    tr_pr.append(header)


def set_cell_border(cell, **kwargs):
    tc = cell._tc
    tc_pr = tc.get_or_add_tcPr()
    tc_borders = tc_pr.first_child_found_in("w:tcBorders")
    if tc_borders is None:
        tc_borders = OxmlElement("w:tcBorders")
        tc_pr.append(tc_borders)
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        edge_data = kwargs.get(edge)
        if not edge_data:
            continue
        tag = f"w:{edge}"
        element = tc_borders.find(qn(tag))
        if element is None:
            element = OxmlElement(tag)
            tc_borders.append(element)
        for key in ("val", "sz", "space", "color"):
            if key in edge_data:
                element.set(qn(f"w:{key}"), str(edge_data[key]))


def add_logo(cell) -> None:
    clear_cell(cell)
    paragraph = cell.paragraphs[0]
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    paragraph.paragraph_format.space_before = Pt(0)
    paragraph.paragraph_format.space_after = Pt(0)
    paragraph.add_run().add_picture(
        str(ROOT / "assets" / "logo-cristo-rey.png"),
        width=Cm(2.2),
    )


def normalize_existing_paragraphs(doc) -> None:
    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                for paragraph in cell.paragraphs:
                    paragraph.paragraph_format.line_spacing = 1.0
                    paragraph.paragraph_format.space_before = Pt(0)
                    paragraph.paragraph_format.space_after = Pt(0)
                    for run in paragraph.runs:
                        if run.font.name not in (None, FONT_BODY, FONT_HEADER):
                            run.font.name = FONT_BODY
                        if run.font.size is not None:
                            size = round(run.font.size.pt)
                            if size not in ALLOWED_SIZES:
                                run.font.size = Pt(SIZE_BODY)


def generate(plan):
    pid = plan["id"]
    destreza = DESTREZAS[plan["destreza"]]
    nee = NEE[plan["nee"]]
    ajustes = NEE_AJUSTES_FASE[plan["nee"]]
    ejemplo = EJEMPLOS_CLASE[pid]
    evaluacion = EVALUACIONES[pid]

    doc = Document(str(TEMPLATE))
    if doc.sections:
        section = doc.sections[0]
        section.orientation = WD_ORIENT.LANDSCAPE
        section.page_width = Cm(27.94)
        section.page_height = Cm(21.59)

    table = doc.tables[0]
    top = top_left_cells(table)

    add_logo(top[(0, 0)])
    clear_cell(top[(0, 4)])
    p = top[(0, 4)].paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    lines = [
        ("UNIDAD EDUCATIVA “CRISTO REY”", True, False, 14),
        ("UNIVERSIDAD TÉCNICA DE MANABÍ", False, False, 14),
        ("Pedagogía de las ciencias experimentales de la Matemática y Física",
         False, True, 11),
    ]
    for index, (text, bold, italic, size) in enumerate(lines):
        run = p.add_run(text)
        set_font(run, size, bold, italic, FONT_HEADER)
        if index < len(lines) - 1:
            run.add_break()
    write_paragraph(top[(0, 19)], f"AÑO LECTIVO:\n{META['anio_lectivo']}",
                    size=11, bold=True,
                    align=WD_ALIGN_PARAGRAPH.CENTER)

    write_label(top[(1, 0)], "1. DATOS INFORMATIVOS:")
    write_rich_paragraph(top[(2, 0)], [
        {"text": "Docente:\n", "bold": True, "size": SIZE_BODY},
        {"text": META["docente"], "bold": True, "size": SIZE_BODY},
    ])
    write_rich_paragraph(top[(2, 7)], [
        {"text": "Área:\n", "bold": True, "size": SIZE_BODY},
        {"text": "Ciencias Naturales", "size": SIZE_BODY},
    ])
    write_rich_paragraph(top[(3, 7)], [
        {"text": "Asignatura:\n", "bold": True, "size": SIZE_BODY},
        {"text": plan["asignatura"], "size": SIZE_BODY},
    ])
    write_rich_paragraph(top[(2, 14)], [
        {"text": "Grado:\n", "bold": True, "size": SIZE_BODY},
    ])
    write_grade(top[(2, 14)], plan["grado"], plan["paralelo"])

    write_rich_paragraph(top[(4, 0)], [
        {"text": "No. / Título de Unidad:\n", "bold": True, "size": SIZE_BODY},
        {"text": plan["unidad"], "size": SIZE_BODY},
        {"text": "\nBloque Curricular:\n", "bold": True, "size": SIZE_BODY},
        {"text": plan["bloque"], "size": SIZE_BODY},
    ])
    write_rich_paragraph(top[(4, 5)], [
        {"text": "Tema:\n", "bold": True, "size": SIZE_BODY},
        {"text": plan["tema"], "size": SIZE_BODY},
        {"text": "\nSubtemas", "bold": True, "size": SIZE_BODY},
    ])
    write_numbered_items(top[(4, 5)], plan["subtemas"], clear=False)
    write_rich_paragraph(top[(4, 14)], [
        {"text": "Objetivo específico\n", "bold": True, "size": SIZE_BODY},
        {"text": plan["objetivo"], "size": SIZE_BODY},
    ])
    top[(4, 14)].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    for paragraph in top[(4, 14)].paragraphs:
        paragraph.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    write_label(top[(5, 0)], "2. PLANIFICACIÓN")
    write_label(
        top[(6, 0)],
        "DESTREZA CON CRITERIO DE DESEMPEÑO A SER DESARROLLADA:",
    )
    write_label(
        top[(6, 14)],
        "CRITERIO DE EVALUACIÓN E INDICADOR PARA LA EVALUACIÓN DEL CRITERIO:",
    )

    clear_cell(top[(7, 0)])
    p = top[(7, 0)].paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.line_spacing = 1.0
    code, rest = destreza["texto"].split(".", 1)
    run = p.add_run(code + ".")
    set_font(run, SIZE_BODY, True)
    run = p.add_run(rest)
    set_font(run, SIZE_BODY)

    clear_cell(top[(7, 14)])
    p = top[(7, 14)].paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.line_spacing = 1.0
    run = p.add_run(destreza["criterio"])
    set_font(run, SIZE_BODY)
    indicator = destreza["indicador"]
    run = p.add_run("\n")
    set_font(run, SIZE_BODY)
    split_at = indicator.rfind("I.")
    if split_at > 0:
        run = p.add_run(indicator[:split_at])
        set_font(run, SIZE_BODY)
        run = p.add_run(indicator[split_at:])
        set_font(run, SIZE_BODY, True)
    else:
        run = p.add_run(indicator)
        set_font(run, SIZE_BODY)

    write_rich_paragraph(top[(8, 0)], [
        {"text": "EJE/ EJES TRANSVERSALES:\n", "bold": True, "size": SIZE_BODY},
        {"text": plan["eje"], "size": SIZE_BODY},
    ])
    write_rich_paragraph(top[(8, 11)], [
        {"text": "PERIODOS:\n", "bold": True, "size": SIZE_BODY},
        {"text": META["periodos"], "size": SIZE_BODY},
    ])
    write_rich_paragraph(top[(8, 16)], [
        {"text": "FECHA:\n", "bold": True, "size": SIZE_BODY},
        {"text": plan["fecha"].replace(" de 2026", " del 2026"),
         "size": SIZE_BODY},
    ])

    write_label(top[(9, 0)], "ACTIVIDADES")
    write_label(top[(9, 9)], "RECURSOS")
    write_label(top[(9, 13)], "INDICADORES DE LOGRO:")
    write_label(top[(9, 17)], "ACTIVIDAD DE EVALUACIÓN\nTÉCNICA / INSTRUMENTO")

    activity = top[(10, 0)]
    clear_cell(activity)
    first = True
    for label, items in (
        ("Experiencia", plan["experiencia"]),
        ("Reflexión", plan["reflexion"]),
        ("Conceptualización", plan["conceptualizacion"]),
        ("Aplicación", plan["aplicacion"]),
    ):
        p = activity.paragraphs[0] if first else activity.add_paragraph()
        first = False
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(label)
        set_font(r, SIZE_BODY, True)
        for item in items:
            p = activity.add_paragraph()
            apply_numbering(p, 1, 0)
            p.paragraph_format.left_indent = Cm(0.45)
            p.paragraph_format.first_line_indent = Cm(-0.25)
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            r = p.add_run("• ")
            set_font(r, SIZE_BODY)
            r = p.add_run(str(item))
            set_font(r, SIZE_BODY)
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    write_bullets(top[(10, 9)], plan["recursos"])
    write_bullets(top[(10, 13)], plan["indicadores"])

    eval_cell = top[(10, 17)]
    clear_cell(eval_cell)
    p = eval_cell.paragraphs[0]
    r = p.add_run(plan["evaluacion_titulo"])
    set_font(r, SIZE_BODY)

    p = eval_cell.add_paragraph()
    r = p.add_run("Ejemplo:")
    set_font(r, SIZE_BODY, True)
    r = p.add_run(" " + ejemplo["enunciado"])
    set_font(r, SIZE_BODY)
    for paso in ejemplo["pasos"]:
        p = eval_cell.add_paragraph()
        apply_numbering(p, 1, 0)
        p.paragraph_format.left_indent = Cm(0.45)
        p.paragraph_format.first_line_indent = Cm(-0.25)
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run("• ")
        set_font(r, SIZE_BODY)
        r = p.add_run(paso)
        set_font(r, SIZE_BODY)
    p = eval_cell.add_paragraph()
    r = p.add_run("Respuesta:")
    set_font(r, SIZE_BODY, True)
    r = p.add_run(" " + ejemplo["respuesta"])
    set_font(r, SIZE_BODY)
    p = eval_cell.add_paragraph()
    r = p.add_run("TÉCNICA:")
    set_font(r, SIZE_BODY, True)
    r = p.add_run(" " + plan["tecnica"])
    set_font(r, SIZE_BODY)
    p = eval_cell.add_paragraph()
    r = p.add_run("INSTRUMENTO:")
    set_font(r, SIZE_BODY, True)
    r = p.add_run(" " + plan["instrumento"])
    set_font(r, SIZE_BODY)
    add_checklist_table(eval_cell, plan["rubrica"])

    write_label(top[(11, 0)], "3. ADAPTACIONES CURRICULARES")

    write_label(
        top[(12, 0)],
        "ESPECIFICACIÓN DE LA NECESIDAD EDUCATIVA/ ESPECIAL",
    )
    write_label(
        top[(12, 2)],
        "ESPECIFICACIÓN DE LA ADAPTACIÓN A SER APLICADA",
    )
    write_label(top[(12, 25)], "INDICADORES DE LOGROS")
    write_label(
        top[(12, 27)],
        "ACTIVIDAD DE EVALUACIÓN\nTÉCNICA E INSTRUMENTO",
    )

    write_label(top[(13, 2)], "DESTREZA CON CRITERIO DE DESEMPEÑO")
    write_label(top[(13, 6)], "ACTIVIDADES DE APRENDIZAJE")
    write_label(top[(13, 12)], "RECURSOS")
    write_label(top[(13, 15)], "INDICADORES DE LOGRO")
    write_label(
        top[(13, 20)],
        "ACTIVIDAD DE EVALUACIÓN\nTÉCNICA / INSTRUMENTO",
    )

    nee_cell = top[(14, 0)]
    clear_cell(nee_cell)
    p = nee_cell.paragraphs[0]
    r = p.add_run("NEE/Tipo:")
    set_font(r, SIZE_BODY, True)
    r = p.add_run(" " + nee["nombre"])
    set_font(r, SIZE_BODY)
    p = nee_cell.add_paragraph()
    r = p.add_run("Adaptación curricular:")
    set_font(r, SIZE_BODY, True)
    r = p.add_run(" Grado 2 (no significativa)")
    set_font(r, SIZE_BODY)
    p = nee_cell.add_paragraph()
    r = p.add_run("Definición:")
    set_font(r, SIZE_BODY, True)
    r = p.add_run(" " + nee["definicion"])
    set_font(r, SIZE_BODY)
    p = nee_cell.add_paragraph()
    r = p.add_run("Características:")
    set_font(r, SIZE_BODY, True)
    write_bullets(nee_cell, nee["caracteristicas"], clear=False)
    p = nee_cell.add_paragraph()
    r = p.add_run("Apoyo:")
    set_font(r, SIZE_BODY, True)
    write_bullets(nee_cell, nee["apoyos"], clear=False)

    clear_cell(top[(14, 2)])
    p = top[(14, 2)].paragraphs[0]
    code, rest = destreza["texto"].split(".", 1)
    r = p.add_run(code + ".")
    set_font(r, SIZE_BODY, True)
    r = p.add_run(rest)
    set_font(r, SIZE_BODY)

    adapt_activity = top[(14, 6)]
    clear_cell(adapt_activity)
    first = True
    adjustment_sets = {
        "Experiencia": ajustes["experiencia"],
        "Reflexión": ajustes["reflexion"],
        "Conceptualización": ajustes["conceptualizacion"],
        "Aplicación": ajustes["aplicacion"],
    }
    for label, items in (
        ("Experiencia", plan["experiencia"]),
        ("Reflexión", plan["reflexion"]),
        ("Conceptualización", plan["conceptualizacion"]),
        ("Aplicación", plan["aplicacion"]),
    ):
        p = adapt_activity.paragraphs[0] if first else adapt_activity.add_paragraph()
        first = False
        r = p.add_run(label)
        set_font(r, SIZE_BODY, True)
        for item in items:
            p = adapt_activity.add_paragraph()
            apply_numbering(p, 1, 0)
            p.paragraph_format.left_indent = Cm(0.45)
            p.paragraph_format.first_line_indent = Cm(-0.25)
            r = p.add_run("• ")
            set_font(r, SIZE_BODY)
            r = p.add_run(item)
            set_font(r, SIZE_BODY)
        p = adapt_activity.add_paragraph()
        r = p.add_run("Ajustes:")
        set_font(r, SIZE_BODY, False, True)
        p = adapt_activity.add_paragraph()
        apply_numbering(p, 2, 0)
        p.paragraph_format.left_indent = Cm(0.9)
        p.paragraph_format.first_line_indent = Cm(-0.25)
        r = p.add_run("– ")
        set_font(r, SIZE_BODY)
        r = p.add_run(adjustment_sets[label])
        set_font(r, SIZE_BODY)

    write_bullets(top[(14, 12)], plan["recursos"])
    write_bullets(top[(14, 15)], plan["indicadores"])

    adapt_eval = top[(14, 20)]
    clear_cell(adapt_eval)
    p = adapt_eval.paragraphs[0]
    r = p.add_run(plan["evaluacion_titulo"])
    set_font(r, SIZE_BODY)
    p = adapt_eval.add_paragraph()
    r = p.add_run("Ejemplo:")
    set_font(r, SIZE_BODY, True)
    r = p.add_run(" " + ejemplo["enunciado"])
    set_font(r, SIZE_BODY)
    p = adapt_eval.add_paragraph()
    r = p.add_run("TÉCNICA:")
    set_font(r, SIZE_BODY, True)
    r = p.add_run(" " + plan["tecnica"])
    set_font(r, SIZE_BODY)
    p = adapt_eval.add_paragraph()
    r = p.add_run("INSTRUMENTO:")
    set_font(r, SIZE_BODY, True)
    r = p.add_run(" " + plan["instrumento"])
    set_font(r, SIZE_BODY)
    add_checklist_table(adapt_eval, plan["rubrica"])

    biblio_cell = top[(15, 0)]
    clear_cell(biblio_cell)
    p = biblio_cell.paragraphs[0]
    r = p.add_run("BIBLIOGRAFÍA:")
    set_font(r, SIZE_BODY, True)
    sources = [
        BIBLIO_GENERAL[0],
        *BIBLIO[(plan["asignatura"], plan["grado"])],
        BIBLIO_GENERAL[1],
        CURRICULO_EGB if "EGB" in plan["grado"] else CURRICULO_BGU,
    ]
    for source in sources:
        p = biblio_cell.add_paragraph()
        p.paragraph_format.left_indent = Cm(0)
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        for index, line in enumerate(str(source).split("\n")):
            r = p.add_run(line)
            set_font(r, SIZE_BODY)
            if index == 0:
                p.add_run(" ")
            else:
                p.add_run("\n")

    signatures = doc.tables[1]
    write_paragraph(signatures.cell(1, 0), "Allyson Campoverde Gaona",
                    size=SIZE_BODY)
    write_paragraph(
        signatures.cell(1, 1),
        "Tutor(a) de Prácticas: PHD. Montenegro León Sandra Elizabeth",
        size=SIZE_BODY,
    )
    write_paragraph(
        signatures.cell(1, 2),
        "Docente Supervisor(a): Ing. Katia Flores",
        size=SIZE_BODY,
    )
    write_paragraph(signatures.cell(2, 0), "Firma:", size=SIZE_BODY)
    write_paragraph(signatures.cell(2, 1), "Firma:", size=SIZE_BODY)
    write_paragraph(signatures.cell(2, 2), "Firma:", size=SIZE_BODY)

    normalize_existing_paragraphs(doc)
    OUT.mkdir(parents=True, exist_ok=True)
    output = OUT / f"planificacion-{pid:02d}-{plan['slug']}.docx"
    doc.save(output)
    return output


def validate(output):
    doc = Document(output)
    errors = []
    prohibited = ("[completar]", "pendiente de verificación", "lorem ipsum")
    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                text = cell.text.strip()
                if not text:
                    continue
                if any(marker in text.lower() for marker in prohibited):
                    errors.append(f"{output.name}: texto incompleto.")
                for paragraph in cell.paragraphs:
                    for run in paragraph.runs:
                        if run.font.name and run.font.name not in ALLOWED_FONTS:
                            if run.font.name not in (None, "Times New Roman"):
                                errors.append(
                                    f"{output.name}: fuente no permitida "
                                    f"{run.font.name}."
                                )
                        if run.font.size is not None:
                            size = round(run.font.size.pt)
                            if size not in ALLOWED_SIZES:
                                errors.append(
                                    f"{output.name}: tamaño no permitido {size} pt."
                                )
    if errors:
        raise SystemExit("Validación DOCX fallida:\n- " + "\n- ".join(errors))


def main():
    for plan in sorted(PLANES, key=lambda item: item["id"]):
        output = generate(plan)
        validate(output)
        print(f"Generado y validado: {output.relative_to(ROOT)}")
    print(f"\nTotal: {len(PLANES)} documentos DOCX validados.")


if __name__ == "__main__":
    main()
