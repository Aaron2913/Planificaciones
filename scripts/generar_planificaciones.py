#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generador de las 24 planificaciones de clase en Markdown.

Uso:
    python scripts/generar_planificaciones.py

El contenido pedagógico vive en scripts/datos_planificaciones.py y en
scripts/contenido_ampliado.py. Este script valida los datos y crea:

    planificaciones/
        README.md
        planificacion-01-.../README.md
        ...
        planificacion-24-.../README.md
"""

from __future__ import annotations

import re
import sys
import unicodedata
from pathlib import Path

# Permite ejecutar el script desde cualquier carpeta.
sys.path.insert(0, str(Path(__file__).resolve().parent))

from contenido_ampliado import (  # noqa: E402
    CONTEXTOS,
    EJEMPLOS_CLASE,
    EVALUACIONES,
    INDICADORES,
    INDICADORES_CONTEXTO,
    MOMENTOS_ADAPTACION,
    NEE_AJUSTES_FASE,
)
from datos_planificaciones import (  # noqa: E402
    BIBLIO,
    DESTREZAS,
    META,
    NEE,
    PLANES,
)

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "planificaciones"

ESCALA_POR_DEFECTO = ["Logrado (2)", "En proceso (1)", "No logrado (0)"]

BIBLIO_GENERAL = [
    "Ministerio de Educación del Ecuador. (2013). Guía de adaptaciones curriculares para la educación inclusiva. https://educacion.gob.ec/wp-content/uploads/downloads/2019/05/Guia-de-adaptaciones-curriculares-para-educacion-inclusiva.pdf",
    "Ministerio de Educación del Ecuador. (2023). Orientaciones para el inicio del año escolar para el régimen Costa-Galápagos 2023–2024. https://recursos.educacion.gob.ec/wp-content/uploads/2023/05/orientaciones-inicio-escolar-costa-galapagos.pdf",
]

CURRICULO_BGU = (
    "Ministerio de Educación del Ecuador. (2025). Currículo priorizado de Bachillerato "
    "con énfasis en competencias comunicacionales, matemáticas, digitales y "
    "socioemocionales. https://educacion.gob.ec/wp-content/uploads/downloads/2025/08/"
    "Curriculo-Priorizado-Bachillerato.pdf"
)

CURRICULO_EGB = (
    "Ministerio de Educación del Ecuador. (2025). Currículo priorizado con énfasis en "
    "competencias comunicacionales, matemáticas, digitales y socioemocionales. "
    "Educación General Básica, Subnivel Medio."
)

CAMPOS_OBLIGATORIOS = [
    "id",
    "slug",
    "tema",
    "area",
    "asignatura",
    "grado",
    "paralelo",
    "unidad",
    "bloque",
    "subtemas",
    "objetivo",
    "destreza",
    "eje",
    "fecha",
    "recursos",
    "experiencia",
    "reflexion",
    "conceptualizacion",
    "aplicacion",
    "indicadores",
    "evaluacion_titulo",
    "evaluacion_pasos",
    "tecnica",
    "instrumento",
    "rubrica",
    "nee",
    "nee_ajustes",
]


def normalizar(texto: str) -> str:
    """Normaliza un tema para comparar que no se repita."""
    texto = unicodedata.normalize("NFKD", texto)
    texto = "".join(c for c in texto if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]+", " ", texto.lower()).strip()


def validar() -> None:
    errores: list[str] = []

    if len(PLANES) != 24:
        errores.append(f"Se esperaban 24 planificaciones y hay {len(PLANES)}.")

    if "40" not in META.get("periodos", ""):
        errores.append(
            "META['periodos'] debe indicar dos períodos de 40 minutos; "
            f"valor actual: {META.get('periodos')!r}."
        )

    ids: set[int] = set()
    temas: dict[str, int] = {}

    for plan in PLANES:
        pid = plan.get("id")
        etiqueta = f"Plan {pid!r} ({plan.get('tema', 'sin tema')})"

        for campo in CAMPOS_OBLIGATORIOS:
            if campo not in plan or plan[campo] in ("", [], None):
                errores.append(f"{etiqueta}: falta el campo obligatorio '{campo}'.")

        if not isinstance(pid, int) or not 1 <= pid <= 24:
            errores.append(f"{etiqueta}: el id debe ser un entero entre 1 y 24.")
        elif pid in ids:
            errores.append(f"{etiqueta}: id repetido.")
        else:
            ids.add(pid)

        tema = normalizar(str(plan.get("tema", "")))
        if tema in temas:
            errores.append(
                f"{etiqueta}: el tema se repite con el plan {temas[tema]}."
            )
        else:
            temas[tema] = pid

        if plan.get("destreza") not in DESTREZAS:
            errores.append(
                f"{etiqueta}: la destreza '{plan.get('destreza')}' no está "
                "registrada en DESTREZAS."
            )

        if plan.get("nee") not in NEE:
            errores.append(
                f"{etiqueta}: la NEE '{plan.get('nee')}' no está registrada."
            )

        clave_biblio = (plan.get("asignatura"), plan.get("grado"))
        if clave_biblio not in BIBLIO:
            errores.append(f"{etiqueta}: no hay bibliografía para {clave_biblio}.")

        for campo_lista in (
            "subtemas",
            "recursos",
            "experiencia",
            "reflexion",
            "conceptualizacion",
            "aplicacion",
            "indicadores",
            "evaluacion_pasos",
            "rubrica",
            "nee_ajustes",
        ):
            valor = plan.get(campo_lista)
            if not isinstance(valor, list) or not valor:
                errores.append(f"{etiqueta}: '{campo_lista}' debe ser una lista con contenido.")

        if not CONTEXTOS.get(pid):
            errores.append(f"{etiqueta}: falta el contexto de la conceptualización.")

        if not INDICADORES.get(pid):
            errores.append(f"{etiqueta}: faltan los indicadores contextualizados.")

        if not INDICADORES_CONTEXTO.get(pid):
            errores.append(f"{etiqueta}: falta el contexto de los indicadores.")

        ejemplo = EJEMPLOS_CLASE.get(pid)
        if not isinstance(ejemplo, dict):
            errores.append(f"{etiqueta}: falta el ejemplo resuelto de clase.")
        else:
            for campo in ("titulo", "enunciado", "pasos", "respuesta"):
                if not ejemplo.get(campo):
                    errores.append(
                        f"{etiqueta}: el ejemplo de clase no tiene '{campo}'."
                    )

        evaluacion = EVALUACIONES.get(pid)
        if not isinstance(evaluacion, dict):
            errores.append(f"{etiqueta}: falta el ejercicio resuelto de evaluación.")
        else:
            for campo in ("titulo", "enunciado", "pasos", "respuesta", "consigna"):
                if not evaluacion.get(campo):
                    errores.append(
                        f"{etiqueta}: la evaluación no tiene '{campo}'."
                    )

    for tipo in NEE:
        ajustes = NEE_AJUSTES_FASE.get(tipo)
        if not isinstance(ajustes, dict):
            errores.append(f"La NEE '{tipo}' no tiene ajustes por momento.")
            continue
        for _, clave in MOMENTOS_ADAPTACION:
            if not ajustes.get(clave):
                errores.append(
                    f"La NEE '{tipo}' no tiene ajuste para el momento '{clave}'."
                )

    faltantes = set(range(1, 25)) - ids
    if faltantes:
        errores.append(f"Faltan los ids: {sorted(faltantes)}.")

    if errores:
        print("No se pudieron generar las planificaciones:\n", file=sys.stderr)
        for error in errores:
            print(f" - {error}", file=sys.stderr)
        raise SystemExit(1)


def vinetas(items: list[str]) -> str:
    return "\n".join(f"- {item}" for item in items)


def tabla_celda(texto: str) -> str:
    """Evita que un texto rompa una tabla Markdown."""
    return str(texto).replace("|", "\\|").replace("\n", "<br>")


def bloque_ejercicio(ejercicio: dict, titulo: str) -> list[str]:
    """Devuelve un ejercicio resuelto con enunciado, pasos y respuesta."""
    lineas = [
        f"**{titulo}:** {ejercicio['titulo']}",
        "",
        f"*{ejercicio['enunciado']}*",
        "",
    ]
    lineas.extend(f"- {paso}" for paso in ejercicio["pasos"])
    lineas.extend(["", f"**Respuesta:** {ejercicio['respuesta']}", ""])
    return lineas


def render_plan(plan: dict) -> str:
    destreza = DESTREZAS[plan["destreza"]]
    nee = NEE[plan["nee"]]
    escala = plan.get("escala", ESCALA_POR_DEFECTO)

    lineas: list[str] = []
    add = lineas.append

    add(f"# Plan de clase N.º {plan['id']:02d}: {plan['tema']}")
    add("")
    add(f"> **{META['institucion']}**  ")
    add(f"> **{META['universidad']}**  ")
    add(f"> {META['carrera']}  ")
    add(f"> **Año lectivo:** {META['anio_lectivo']}")
    add("")

    add("## 1. Datos informativos")
    add("")
    add("| Campo | Detalle |")
    add("|---|---|")
    add(f"| **Docente** | {tabla_celda(META['docente'])} |")
    area = "Ciencias Naturales" if plan["asignatura"] == "Física" else plan["area"]
    add(f"| **Área** | {tabla_celda(area)} |")
    add(f"| **Asignatura** | {tabla_celda(plan['asignatura'])} |")
    add(f"| **Grado / curso** | {tabla_celda(plan['grado'])} |")
    add(f"| **Paralelo** | {tabla_celda(plan['paralelo'])} |")
    add(f"| **Unidad** | {tabla_celda(plan['unidad'])} |")
    add(f"| **Bloque curricular** | {tabla_celda(plan['bloque'])} |")
    add(f"| **Tema** | {tabla_celda(plan['tema'])} |")
    add(f"| **Subtemas** | {tabla_celda('<br>'.join(plan['subtemas']))} |")
    add(f"| **Objetivo específico** | {tabla_celda(plan['objetivo'])} |")
    add("")

    add("## 2. Planificación")
    add("")
    add("### Destreza con criterio de desempeño")
    add("")
    add(f"**{destreza['texto']}**")
    add("")
    add("### Criterio de evaluación e indicador")
    add("")
    add(destreza["criterio"])
    add("")
    add(f"**Indicador para la evaluación del criterio:** {destreza['indicador']}")
    add("")
    add("| Eje transversal | Períodos | Fecha |")
    add("|---|---|---|")
    add(
        f"| {tabla_celda(plan['eje'])} | {tabla_celda(META['periodos'])} "
        f"| {tabla_celda(plan['fecha'])} |"
    )
    add("")

    add("### Actividades")
    add("")
    add("#### Experiencia")
    add("")
    add(vinetas(plan["experiencia"]))
    add("")
    add("#### Reflexión")
    add("")
    add(vinetas(plan["reflexion"]))
    add("")
    add("#### Conceptualización")
    add("")
    add(f"**Contexto:** {CONTEXTOS[plan['id']]}")
    add("")
    add("**Desarrollo conceptual:**")
    add("")
    conceptos = [
        item
        for item in plan["conceptualizacion"]
        if not item.strip().lower().startswith("ejemplo")
    ]
    add(vinetas(conceptos))
    add("")
    lineas.extend(bloque_ejercicio(EJEMPLOS_CLASE[plan["id"]], "Ejercicio resuelto en clase"))
    add("#### Aplicación")
    add("")
    add(vinetas(plan["aplicacion"]))
    add("")

    add("### Recursos")
    add("")
    add(vinetas(plan["recursos"]))
    add("")

    add("### Indicadores de logro")
    add("")
    add(
        f"**Contexto:** Se valoran en situaciones de "
        f"{INDICADORES_CONTEXTO[plan['id']]}, así como en las producciones y "
        "explicaciones que realiza el estudiante durante la clase."
    )
    add("")
    add(vinetas(INDICADORES[plan["id"]]))
    add("")

    add("### Actividad de evaluación")
    add("")
    add(f"**{plan['evaluacion_titulo']}**")
    add("")
    lineas.extend(
        bloque_ejercicio(
            EVALUACIONES[plan["id"]],
            "Ejercicio de evaluación resuelto",
        )
    )
    add(f"**Consigna para el estudiante:** {EVALUACIONES[plan['id']]['consigna']}")
    add("")
    add("**Pasos de la actividad de evaluación:**")
    add("")
    add(vinetas(plan["evaluacion_pasos"]))
    add("")
    add(f"**Técnica:** {plan['tecnica']}  ")
    add(f"**Instrumento:** {plan['instrumento']}")
    add("")
    add("#### Rúbrica / lista de cotejo")
    add("")
    add("| Criterio | " + " | ".join(escala) + " |")
    add("|---|" + "|".join([":---:"] * len(escala)) + "|")
    for criterio in plan["rubrica"]:
        add(
            f"| {tabla_celda(criterio)} | "
            + " | ".join(["☐"] * len(escala))
            + " |"
        )
    add("")

    add("## 3. Adaptaciones curriculares")
    add("")
    add("| NEE / Tipo | Adaptación curricular |")
    add("|---|---|")
    add(f"| {tabla_celda(nee['nombre'])} | Grado 2 (no significativa) |")
    add("")
    add(f"**Definición:** {nee['definicion']}")
    add("")
    add("**Características:**")
    add("")
    add(vinetas(nee["caracteristicas"]))
    add("")
    add("**Apoyos:**")
    add("")
    add(vinetas(nee["apoyos"]))
    add("")
    add("### Adaptación aplicada a esta planificación")
    add("")
    add(
        "**La destreza no se modifica.** Se mantienen la destreza con criterio de "
        "desempeño, el criterio de evaluación y el indicador oficial. Los apoyos se "
        "aplican en los momentos de la clase y en los recursos, de acuerdo con la NEE."
    )
    add("")
    add("| Momento | Ajuste |")
    add("|---|---|")
    for etiqueta, clave in MOMENTOS_ADAPTACION:
        add(
            f"| **{etiqueta}** | "
            f"{tabla_celda(NEE_AJUSTES_FASE[plan['nee']][clave])} |"
        )
    add("")
    add("**Ajustes específicos de esta clase:**")
    add("")
    add(vinetas(plan["nee_ajustes"]))
    add("")

    add("## Bibliografía")
    add("")
    for item in BIBLIO[(plan["asignatura"], plan["grado"])]:
        add(f"- {item}")
    curriculo = CURRICULO_EGB if "EGB" in plan["grado"] else CURRICULO_BGU
    add(f"- {curriculo}")
    for item in BIBLIO_GENERAL:
        add(f"- {item}")
    add("")

    add("## Firmas")
    add("")
    add("| ELABORADO | REVISADO | APROBADO |")
    add("|---|---|---|")
    add(
        "| Allyson Campoverde Gaona | Tutor(a) de Prácticas: PHD. "
        "Montenegro León Sandra Elizabeth | Docente Supervisor(a): Ing. Katia Flores |"
    )
    add("| Firma: | Firma: | Firma: |")
    add("")

    return "\n".join(lineas)


def render_indice() -> str:
    lineas: list[str] = []
    add = lineas.append

    add("# Planificaciones de clase 2026")
    add("")
    add(
        "Repositorio con **24 planificaciones de clase** desarrolladas para dos "
        "períodos de **40 minutos** cada una. Todas mantienen la estructura "
        "institucional de la Unidad Educativa “Cristo Rey” y la Universidad Técnica "
        "de Manabí."
    )
    add("")
    add("## Características del conjunto")
    add("")
    add("- 24 temas distintos, sin repeticiones.")
    add("- Destrezas copiadas literalmente del currículo priorizado.")
    add("- Fases de aprendizaje: experiencia, reflexión, conceptualización y aplicación.")
    add("- Contexto y ejercicio resuelto en la conceptualización de cada plan.")
    add("- Indicadores de logro contextualizados.")
    add(
        "- Evaluación con un ejercicio resuelto distinto de la experiencia y de la "
        "aplicación, además de técnica, instrumento y rúbrica."
    )
    add(
        "- Adaptación curricular de grado 2 (no significativa) por momento: "
        "experiencia, reflexión, conceptualización, aplicación, recursos e indicadores."
    )
    add("- La destreza no se ajusta en las adaptaciones curriculares.")
    add("- Bibliografía y firmas institucionales.")
    add("")
    add("## Cómo regenerar los archivos")
    add("")
    add("```bash")
    add("python scripts/generar_planificaciones.py")
    add("```")
    add("")
    add(
        "El contenido editable está en `scripts/datos_planificaciones.py` y en "
        "`scripts/contenido_ampliado.py`. El script valida que existan 24 planes, "
        "que los temas no se repitan, que cada destreza esté registrada y que cada "
        "plan tenga contexto, ejemplo de clase, ejercicio de evaluación y ajustes "
        "por momento antes de escribir los archivos."
    )
    add("")
    add("## Índice de planificaciones")
    add("")
    add("| N.º | Tema | Asignatura | Curso | Destreza | Fecha |")
    add("|---:|---|---|---|---|---|")
    for plan in sorted(PLANES, key=lambda p: p["id"]):
        archivo = f"planificacion-{plan['id']:02d}-{plan['slug']}/README.md"
        add(
            f"| {plan['id']:02d} | [{tabla_celda(plan['tema'])}]({archivo}) "
            f"| {tabla_celda(plan['asignatura'])} | {tabla_celda(plan['grado'])} "
            f"| `{plan['destreza']}` | {tabla_celda(plan['fecha'])} |"
        )
    add("")
    add("## Documentos de apoyo")
    add("")
    add("- [Prompt maestro para generar o completar planificaciones](../PROMPT_MAESTRO.md)")
    add("- [Generador de los archivos Markdown](../scripts/generar_planificaciones.py)")
    add("- [Datos editables de las planificaciones](../scripts/datos_planificaciones.py)")
    add("")

    return "\n".join(lineas)


def main() -> None:
    validar()
    OUT.mkdir(parents=True, exist_ok=True)

    for plan in sorted(PLANES, key=lambda p: p["id"]):
        carpeta = OUT / f"planificacion-{plan['id']:02d}-{plan['slug']}"
        carpeta.mkdir(parents=True, exist_ok=True)
        archivo = carpeta / "README.md"
        archivo.write_text(render_plan(plan), encoding="utf-8")
        print(f"Generado: {archivo.relative_to(ROOT)}")

    indice = OUT / "README.md"
    indice.write_text(render_indice(), encoding="utf-8")
    print(f"Generado: {indice.relative_to(ROOT)}")
    print(f"\nTotal: {len(PLANES)} planificaciones y 1 índice.")


if __name__ == "__main__":
    main()
