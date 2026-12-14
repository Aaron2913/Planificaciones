#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Genera los 24 DOCX usando exactamente la plantilla institucional DOCX."""

import sys
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Pt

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

BIBLIO_GENERAL = [
    "Guía de adaptación curricular: Ministerio de Educación del Ecuador. (2013). "
    "Guía de adaptaciones curriculares para la educación inclusiva.",
    "Ministerio de Educación del Ecuador. (2023). Orientaciones para el inicio del "
    "año escolar para el régimen Costa-Galápagos 2023–2024.",
]

CURRICULO_BGU = (
    "Ministerio de Educación del Ecuador. (2025). Currículo priorizado de Bachillerato "
    "con énfasis en competencias comunicacionales, matemáticas, digitales y "
    "socioemocionales."
)

CURRICULO_EGB = (
    "Ministerio de Educación del Ecuador. (2025). Currículo priorizado con énfasis en "
    "competencias comunicacionales, matemáticas, digitales y socioemocionales."
)


def set_text(cell, text: str, size: float = 8.5, bold: bool = False) -> None:
    """Reemplaza el texto de una celda conservando su ubicación y formato."""
    cell.text = ""
    paragraph = cell.paragraphs[0]
    paragraph.paragraph_format.space_before = Pt(0)
    paragraph.paragraph_format.space_after = Pt(0)
    for index, line in enumerate(str(text).split("\n")):
        if index:
            paragraph = cell.add_paragraph()
            paragraph.paragraph_format.space_before = Pt(0)
            paragraph.paragraph_format.space_after = Pt(0)
        run = paragraph.add_run(line)
        run.font.name = "Arial"
        run.font.size = Pt(size)
        run.bold = bold


def set_font(cell, size: float, bold: bool = False, italic: bool = False,
             font_name: str = "Arial") -> None:
    for paragraph in cell.paragraphs:
        paragraph.paragraph_format.space_before = Pt(0)
        paragraph.paragraph_format.space_after = Pt(0)
        for run in paragraph.runs:
            run.font.name = font_name
            run.font.size = Pt(size)
            run.bold = bold
            run.italic = italic


def add_logo(cell, logo_path: Path, width_cm: float = 2.2) -> None:
    cell.text = ""
    paragraph = cell.paragraphs[0]
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    paragraph.paragraph_format.space_before = Pt(0)
    paragraph.paragraph_format.space_after = Pt(0)
    from docx.shared import Cm
    paragraph.add_run().add_picture(str(logo_path), width=Cm(width_cm))


def add_bullets(cell, items, size: float = 8.5) -> None:
    cell.text = ""
    for index, item in enumerate(items):
        paragraph = cell.paragraphs[0] if index == 0 else cell.add_paragraph()
        paragraph.paragraph_format.space_before = Pt(0)
        paragraph.paragraph_format.space_after = Pt(0)
        run = paragraph.add_run(f"• {item}")
        run.font.name = "Arial"
        run.font.size = Pt(size)


def table0_top_left_cells(table):
    """Devuelve las celdas superiores izquierdas de todas las celdas combinadas."""
    result = {}
    seen = set()
    for ri, row in enumerate(table.rows):
        for ci, cell in enumerate(row.cells):
            key = id(cell._tc)
            if key in seen:
                continue
            seen.add(key)
            result[(ri, ci)] = cell
    return result


def clear_template(table):
    for ri, row in enumerate(table.rows):
        for ci, cell in enumerate(row.cells):
            set_text(cell, "")


def generate(plan):
    pid = plan["id"]
    destreza = DESTREZAS[plan["destreza"]]
    nee = NEE[plan["nee"]]
    ajustes = NEE_AJUSTES_FASE[plan["nee"]]
    ejemplo = EJEMPLOS_CLASE[pid]
    evaluacion = EVALUACIONES[pid]

    doc = Document(str(TEMPLATE))
    table = doc.tables[0]
    top = table0_top_left_cells(table)
    clear_template(table)

    add_logo(top[(0, 0)], ROOT / "assets" / "logo-cristo-rey.png", 2.2)
    set_text(
        top[(0, 4)],
        "UNIDAD EDUCATIVA “CRISTO REY”\n"
        "UNIVERSIDAD TÉCNICA DE MANABÍ\n"
        "Pedagogía de las ciencias experimentales de la Matemática y Física",
        10.5,
        True,
    )
    top[(0, 4)].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
    for pi, paragraph in enumerate(top[(0, 4)].paragraphs):
        for run in paragraph.runs:
            run.font.name = "Times New Roman" if pi < 2 else "Arial"
            run.font.size = Pt(12 if pi == 0 else 10.5 if pi == 1 else 10)
            run.bold = pi < 2
            run.italic = pi == 2
    set_text(top[(0, 19)], f"AÑO LECTIVO:\n{META['anio_lectivo']}", 9, True)

    set_text(top[(1, 0)], "1. DATOS INFORMATIVOS:", 9, True)
    set_text(top[(2, 0)], f"Docente:\n{META['docente']}", 9.2)
    set_text(top[(2, 7)], f"Área:\n{plan['area']}", 9.2)
    set_text(top[(2, 14)], f"Grado:\n{plan['grado']}  Paralelo:\n{plan['paralelo']}", 9.2)
    set_text(top[(3, 7)], f"Asignatura:\n{plan['asignatura']}", 9.2)

    set_text(
        top[(4, 0)],
        f"No. y título de Unidad:\n{plan['unidad']}\n\nBloque Curricular:\n{plan['bloque']}",
        9.2,
    )
    set_text(
        top[(4, 5)],
        f"Tema:\n{plan['tema']}\n\nSubtemas:\n" +
        "\n".join(f"- {item}" for item in plan["subtemas"]),
        9.2,
    )
    set_text(top[(4, 14)], f"Objetivo específico:\n{plan['objetivo']}", 9.2)

    set_text(top[(5, 0)], "2. PLANIFICACIÓN", 10, True)
    set_text(
        top[(6, 0)],
        "DESTREZA CON CRITERIO DE DESEMPEÑO A SER DESARROLLADA:",
        8.5,
        True,
    )
    set_text(
        top[(6, 14)],
        "CRITERIO DE EVALUACIÓN E INDICADOR PARA LA EVALUACIÓN DEL CRITERIO:",
        8.5,
        True,
    )
    set_text(top[(7, 0)], destreza["texto"], 9.2)
    set_text(
        top[(7, 14)],
        f"{destreza['criterio']}\n\n{destreza['indicador']}",
        9.2,
    )

    set_text(top[(8, 0)], f"EJE/ EJES TRANSVERSALES:\n{plan['eje']}", 9.2)
    set_text(top[(8, 11)], f"PERIODOS:\n{META['periodos']}", 9.2)
    set_text(top[(8, 16)], f"FECHA:\n{plan['fecha']}", 9.2)

    set_text(top[(9, 0)], "ACTIVIDADES", 8.5, True)
    set_text(top[(9, 9)], "RECURSOS", 8.5, True)
    set_text(top[(9, 13)], "INDICADORES DE LOGRO:", 8.5, True)
    set_text(
        top[(9, 17)],
        "ACTIVIDAD DE EVALUACIÓN\nTÉCNICA / INSTRUMENTO",
        8.5,
        True,
    )

    activity_lines = ["Experiencia:"]
    activity_lines += [f"- {item}" for item in plan["experiencia"]]
    activity_lines += ["", "Reflexión:"]
    activity_lines += [f"- {item}" for item in plan["reflexion"]]
    activity_lines += ["", "Conceptualización:", f"Contexto: {CONTEXTOS[pid]}",
                       "", "Desarrollo conceptual:"]
    activity_lines += [f"- {item}" for item in plan["conceptualizacion"]]
    activity_lines += [
        "",
        f"Ejemplo resuelto en clase: {ejemplo['titulo']}",
        ejemplo["enunciado"],
    ]
    activity_lines += [f"- {paso}" for paso in ejemplo["pasos"]]
    activity_lines += [f"Respuesta: {ejemplo['respuesta']}", "", "Aplicación:"]
    activity_lines += [f"- {item}" for item in plan["aplicacion"]]
    set_text(top[(10, 0)], "\n".join(activity_lines), 9.0)

    add_bullets(top[(10, 9)], plan["recursos"], 9.0)
    add_bullets(top[(10, 13)], plan["indicadores"], 9.0)

    evaluation_lines = [
        f"ACTIVIDAD DE EVALUACIÓN:\n{plan['evaluacion_titulo']}",
        f"Ejercicio resuelto: {evaluacion['titulo']}",
        evaluacion["enunciado"],
    ]
    evaluation_lines += [f"- {paso}" for paso in evaluacion["pasos"]]
    evaluation_lines += [
        f"Respuesta: {evaluacion['respuesta']}",
        f"Consigna para el estudiante: {evaluacion['consigna']}",
        f"Técnica:\n{plan['tecnica']}",
        f"Instrumento:\n{plan['instrumento']}",
        "",
        "RÚBRICA:",
        "Criterio | Logrado (2) | En proceso (1) | No logrado (0)",
    ]
    evaluation_lines += [
        f"- {criterio} | ☐ | ☐ | ☐"
        for criterio in plan["rubrica"]
    ]
    set_text(top[(10, 17)], "\n".join(evaluation_lines), 8.8)

    set_text(top[(11, 0)], "3. ADAPTACIONES CURRICULARES", 10, True)
    top[(11, 0)].paragraphs[0].paragraph_format.page_break_before = True
    set_text(
        top[(12, 0)],
        "ESPECIFICACIÓN DE LA NECESIDAD EDUCATIVA/ ESPECIAL",
        8,
        True,
    )
    set_text(top[(12, 2)], "ESPECIFICACIÓN DE LA ADAPTACIÓN A SER APLICADA", 8, True)
    set_text(top[(12, 25)], "INDICADORES DE LOGROS", 8, True)
    set_text(
        top[(12, 27)],
        "ACTIVIDAD DE EVALUACIÓN\nTÉCNICA E INSTRUMENTO",
        8,
        True,
    )

    set_text(top[(13, 2)], "DESTREZA CON CRITERIO DE DESEMPEÑO", 8, True)
    set_text(top[(13, 6)], "ACTIVIDADES DE APRENDIZAJE", 8, True)
    set_text(top[(13, 12)], "RECURSOS", 8, True)
    set_text(top[(13, 15)], "INDICADORES DE LOGRO", 8, True)
    set_text(
        top[(13, 20)],
        "ACTIVIDAD DE EVALUACIÓN\nTÉCNICA / INSTRUMENTO",
        8,
        True,
    )

    nee_text = (
        f"NEE/Tipo: {nee['nombre']}\n"
        "Adaptación curricular: Grado 2 (no significativa)\n\n"
        f"Definición:\n{nee['definicion']}\n\nCaracterísticas:\n" +
        "\n".join(f"- {item}" for item in nee["caracteristicas"]) +
        "\n\nApoyos:\n" +
        "\n".join(f"- {item}" for item in nee["apoyos"])
    )
    set_text(top[(14, 0)], nee_text, 8.0)

    set_text(
        top[(14, 2)],
        "La destreza no se modifica:\n\n" + destreza["texto"],
        8.0,
    )
    set_text(
        top[(14, 6)],
        f"Experiencia:\n{ajustes['experiencia']}\n\n"
        f"Reflexión:\n{ajustes['reflexion']}\n\n"
        f"Conceptualización:\n{ajustes['conceptualizacion']}\n\n"
        f"Aplicación:\n{ajustes['aplicacion']}\n\n"
        "Ajustes específicos de esta clase:\n" +
        "\n".join(f"- {item}" for item in plan["nee_ajustes"]),
        8.0,
    )

    set_text(top[(14, 12)], ajustes["recursos"], 8.0)
    set_text(
        top[(14, 15)],
        ajustes["indicadores"] + "\n" + "\n".join(f"- {item}" for item in plan["indicadores"]),
        8.0,
    )
    set_text(
        top[(14, 20)],
        f"ACTIVIDAD DE EVALUACIÓN:\n{plan['evaluacion_titulo']}\n\n"
        f"Técnica:\n{plan['tecnica']}\n\n"
        f"Instrumento:\n{plan['instrumento']}\n\n"
        "Se mantiene la técnica y el instrumento. Se permite lectura oral de la "
        "consigna, tiempo flexible y respuesta oral, gráfica o escrita según la NEE.",
        8.0,
    )

    bibliography = ["BIBLIOGRAFÍA:"]
    bibliography += BIBLIO[(plan["asignatura"], plan["grado"])]
    bibliography += BIBLIO_GENERAL
    bibliography += [CURRICULO_EGB if "EGB" in plan["grado"] else CURRICULO_BGU]
    set_text(top[(15, 0)], "\n".join(bibliography), 8.2)
    top[(15, 0)].paragraphs[0].paragraph_format.page_break_before = True

    # La segunda tabla conserva los títulos y nombres institucionales de la plantilla.
    if len(doc.tables) > 1:
        signatures = doc.tables[1]
        set_text(signatures.cell(1, 0), "Allyson Cristhina Campoverde Gaona", 8.5)
        set_text(
            signatures.cell(1, 1),
            "Tutor(a) de Prácticas: PHD. Montenegro León Sandra Elizabeth",
            8.5,
        )
        set_text(
            signatures.cell(1, 2),
            "Docente Supervisor(a): Ing. Katia Flores",
            8.5,
        )
        set_text(signatures.cell(2, 0), "Firma:", 8.5)
        set_text(signatures.cell(2, 1), "Firma:", 8.5)
        set_text(signatures.cell(2, 2), "Firma:", 8.5)

    OUT.mkdir(parents=True, exist_ok=True)
    output = OUT / f"planificacion-{pid:02d}-{plan['slug']}.docx"
    doc.save(output)
    return output


def main():
    for plan in sorted(PLANES, key=lambda item: item["id"]):
        output = generate(plan)
        print(f"Generado: {output.relative_to(ROOT)}")
    print(f"\nTotal: {len(PLANES)} documentos DOCX.")


if __name__ == "__main__":
    main()
