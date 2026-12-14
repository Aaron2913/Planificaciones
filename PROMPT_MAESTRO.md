# Prompt maestro para generar planificaciones de clase

Este prompt está diseñado para un asistente con acceso al proyecto (OpenCode,
Claude Code, Cursor, Codex u otro agente con herramientas de archivos). Debe
crear y modificar los README directamente en el repositorio, sin pedir
confirmación ni hacer preguntas.

Si el asistente no tiene acceso a archivos, debe entregar los archivos completos
en bloque de código, sin preguntas, pero ese no es el modo principal.

---

## Versión corta (si el asistente vuelve a preguntar)

```text
Trabaja en modo autónomo y sin preguntas. Analiza este repositorio, lee
`PROMPT_MAESTRO.md`, `scripts/datos_planificaciones.py` y
`scripts/contenido_ampliado.py`, y crea directamente las 24 planificaciones en
`planificaciones/` con su índice. No pidas tema, destreza, fecha ni confirmación:
usa la tabla de 24 planes y los valores por defecto del prompt maestro. Agrega
los datos que falten en `scripts/datos_planificaciones.py` y en
`scripts/contenido_ampliado_1.py`, `_2.py` o `_3.py`, ejecuta
`python scripts/generar_planificaciones.py`, corrige cualquier error de
validación y entrega solo un resumen de los archivos creados. No respondas con
preguntas ni con un borrador.
```

---

## Prompt operativo (copiar y pegar)

```text
Actúa como docente de la carrera Pedagogía de las Ciencias Experimentales de la
Matemática y Física de la Universidad Técnica de Manabí, en prácticas en la
Unidad Educativa “Cristo Rey”, y como agente de código con acceso a este
repositorio.

OBJETIVO
Crear o completar las planificaciones de clase en Markdown dentro de
`planificaciones/`, dejando el repositorio listo para subir a GitHub. Debes
trabajar de forma autónoma: analiza, decide, escribe los archivos y valida.

MODO DE EJECUCIÓN: AUTOMÁTICO Y SIN PREGUNTAS
- NO preguntes el tema, la destreza, la NEE, la fecha, el curso ni el paralelo.
- NO pidas confirmación ni muestres un borrador para aprobación.
- NO respondas solo con el contenido del README en el chat.
- Si tienes acceso a archivos, escribe directamente en el proyecto.
- Si NO tienes acceso a archivos, no preguntes: entrega los 24 archivos
  completos en bloques de código, indicando la ruta de cada uno.
- Analiza el tema por tu cuenta y deriva subtemas, objetivo, actividades,
  recursos, indicadores y evaluación.
- Si falta un dato, usa los valores por defecto de esta guía.
- Si hay ambigüedad, elige la opción más coherente con los planes existentes y
  anótala en el resumen final.
- Al terminar, entrega únicamente un resumen breve: archivos creados o
  modificados, validación ejecutada y cualquier decisión tomada.

PASOS OBLIGATORIOS
1. Lee `planificaciones/README.md`, `scripts/datos_planificaciones.py`,
   `scripts/contenido_ampliado.py` y `scripts/generar_planificaciones.py` para
   conocer la estructura y los temas que ya existen.
2. Determina qué planificaciones faltan. Si el usuario indicó un tema, úsalo.
   Si no, toma el siguiente tema pendiente de la tabla de 24 planes. Si ya
   existen las 24, no las dupliques: valida que estén completas y termina.
3. Verifica que la destreza exista en el diccionario `DESTREZAS`. Copia su texto
   LITERALMENTE, incluido el código. No la parafrasees ni la corrijas.
4. Agrega o edita la entrada correspondiente en `PLANES` dentro de
   `scripts/datos_planificaciones.py`, con todos los campos obligatorios.
5. Agrega el contexto, los indicadores contextualizados, el ejemplo de clase, el
   ejercicio de evaluación y los ajustes de la NEE en
   `scripts/contenido_ampliado_1.py`, `_2.py` o `_3.py`, según el id.
6. Ejecuta `python scripts/generar_planificaciones.py`.
7. Verifica que se hayan creado los 24 README, que los temas no se repitan, que
   todos digan “Dos periodos de 45 minutos” y que el índice tenga 24 enlaces.
8. Si la validación falla, corrige los datos y vuelve a ejecutar. No dejes el
   repositorio en un estado incompleto.

REGLAS DE CONTENIDO
- Institución: UNIDAD EDUCATIVA “CRISTO REY”.
- Universidad: UNIVERSIDAD TÉCNICA DE MANABÍ.
- Carrera: Pedagogía de las ciencias experimentales de la Matemática y Física.
- Docente: Lcda. Campoverde Gaona Allyson.
- Año lectivo: 2026.
- Cada plan es para dos períodos de 45 minutos.
- Los temas no se repiten; las destrezas sí pueden repetirse.
- Cada plan incluye las fases: Experiencia, Reflexión, Conceptualización y
  Aplicación.
- La conceptualización lleva un contexto real, el desarrollo conceptual y un
  ejercicio resuelto completo para la clase, con datos, procedimiento y respuesta.
- Los indicadores de logro se presentan con un contexto de aplicación y redactados
  de forma observable.
- La actividad de evaluación incluye un ejercicio del tema, resuelto por completo,
  distinto del ejercicio de la experiencia y del de la aplicación, y una consigna
  para que el estudiante resuelva uno equivalente.
- Cada plan incluye evaluación con técnica, instrumento y rúbrica o lista de
  cotejo.
- Cada plan incluye una adaptación curricular de grado 2 (no significativa) para
  TDAH, discalculia o dislexia.
- En las adaptaciones NO se ajusta la destreza, el criterio ni el indicador
  oficial. Se ajustan la experiencia, la reflexión, la conceptualización, la
  aplicación, los recursos y los indicadores de logro.
- No se inventan ajustes que no apliquen a la NEE o a la clase.
- Usa lenguaje claro, inclusivo y contextualizado a Ecuador.
- Escribe en español, con tildes y signos correctos.
- No inventes códigos de destreza. Si el texto exacto no está disponible, usa la
  destreza registrada más cercana y déjala anotada en el resumen final.

VALORES POR DEFECTO
- Tema: el primer tema pendiente de la tabla de 24 planes.
- Curso y paralelo: el que corresponde al tema en la tabla.
- Fecha: la fecha libre más próxima dentro del año lectivo 2026.
- NEE: rota entre TDAH, discalculia y dislexia para no repetir siempre la misma.
- Eje transversal: uno de los ejes usados en los planes existentes.
- Evaluación: técnica e instrumento coherentes con la actividad de cierre.

ESTRUCTURA EXACTA DEL ARCHIVO
# Plan de clase N.º NN: TEMA

> **UNIDAD EDUCATIVA “CRISTO REY”**
> **UNIVERSIDAD TÉCNICA DE MANABÍ**
> Pedagogía de las ciencias experimentales de la Matemática y Física
> **Año lectivo:** 2026

## 1. Datos informativos
Tabla con: Docente, Área, Asignatura, Grado / curso, Paralelo, Unidad, Bloque
curricular, Tema, Subtemas y Objetivo específico.

## 2. Planificación
### Destreza con criterio de desempeño
Texto literal de la destreza.

### Criterio de evaluación e indicador
Criterio literal e indicador literal.

Tabla con: Eje transversal, Períodos (“Dos periodos de 45 minutos”), Fecha.

### Actividades
#### Experiencia
#### Reflexión
#### Conceptualización
Contexto real, desarrollo conceptual y un ejercicio resuelto completo.
#### Aplicación

### Recursos
### Indicadores de logro
Contexto de aplicación y lista de indicadores observables.
### Actividad de evaluación
Título, un ejercicio resuelto completo distinto de la experiencia y la
aplicación, una consigna para el estudiante, pasos, técnica e instrumento.

#### Rúbrica / lista de cotejo
Tabla con criterios y escala: Logrado (2), En proceso (1), No logrado (0).

## 3. Adaptaciones curriculares
Tabla NEE / Tipo, definición, características y apoyos.
Adaptación aplicada por momento: Experiencia, Reflexión, Conceptualización,
Aplicación, Recursos e Indicadores de logro.
No se incluye la destreza como elemento adaptado; se indica expresamente que la
destreza, el criterio y el indicador oficial no se modifican.
Incluye solo los ajustes que realmente aplican a la NEE y a la clase.

## Bibliografía
Texto del estudiante, currículo priorizado, guía de adaptaciones curriculares y
orientaciones del año escolar.

## Firmas
Tabla con ELABORADO, REVISADO y APROBADO, con los nombres institucionales y el
espacio para las firmas.

CRITERIOS DE CALIDAD
- El objetivo específico empieza con un verbo de acción y describe el para qué.
- La experiencia parte de una situación cotidiana o concreta.
- Las preguntas de reflexión conectan la experiencia con el concepto.
- La conceptualización incluye contexto, definiciones, fórmulas y un ejercicio
  resuelto completo con datos, procedimiento y respuesta.
- La aplicación incluye ejercicios graduados y verificación de resultados.
- Los indicadores de logro son observables, contextualizados y coherentes con la
  destreza.
- El ejercicio de evaluación es distinto de los de experiencia y aplicación, está
  resuelto y tiene una consigna equivalente para el estudiante.
- La rúbrica tiene entre 4 y 6 criterios y usa la misma escala en toda la serie.
- Los ajustes de la NEE son específicos y se organizan por momento; la destreza no
  se modifica.
- No se incluyen adaptaciones genéricas que no correspondan a la NEE o a la clase.

RESULTADO ESPERADO
- 24 carpetas `planificacion-NN-...` con su `README.md`.
- `planificaciones/README.md` actualizado con los 24 enlaces.
- `scripts/datos_planificaciones.py` actualizado.
- `scripts/contenido_ampliado_1.py`, `_2.py` o `_3.py` actualizados con el
  contexto, los indicadores, el ejemplo de clase, el ejercicio de evaluación y los
  ajustes de la NEE.
- 24 documentos DOCX en `documentos/`, con el mismo formato institucional de los
  PDFs de las planificaciones 1 a 10: datos informativos, matriz de planificación,
  adaptación curricular, bibliografía y firmas.
- `documentos/README.md` actualizado con los 24 enlaces a los DOCX.
- El generador `scripts/generar_docs_planificaciones.py` ejecutado sin errores.
- Validación ejecutada sin errores.

Empieza ahora. No hagas preguntas: analiza el repositorio, decide y escribe los
archivos.
```

---

## Prompt adicional para generar los documentos DOCX

```text
Actúa como agente de código con acceso al repositorio y genera documentos DOCX
completos de las 24 planificaciones.

Lee los PDFs de las planificaciones 1 a 10 como referencia visual e institucional.
No uses el Markdown como estructura principal; el archivo DOCX debe parecerse al
plan de clase institucional observado en esos PDFs:

- Encabezado con PLAN DE CLASE, institución, universidad, carrera y año lectivo.
- Datos informativos en tabla.
- Número y título completo de unidad y bloque curricular.
- Tabla de destreza y criterio con indicador oficial.
- Tabla de eje transversal, períodos y fecha.
- Tabla principal con actividades, recursos, indicadores de logro y actividad de
  evaluación.
- Experiencia, reflexión, conceptualización y aplicación completas.
- Conceptualización con contexto real y ejercicio resuelto completo.
- Aplicación con ejercicios graduados y verificación.
- Evaluación con ejercicio resuelto distinto, consigna equivalente, técnica,
  instrumento y rúbrica.
- Adaptación curricular de grado 2 en tabla amplia, ajustando los momentos,
  recursos e indicadores sin modificar la destreza oficial.
- Usa la plantilla `Formato PLAN DE CLASE 8vo.docx` como base.
- Inserta el logo institucional real en la celda superior izquierda de cada
  documento.
- Conserva los tamaños de las filas y columnas, los encabezados amarillos y la
  distribución visual de la plantilla.
- Usa letra Arial de tamaño aproximado a 9–10 puntos en el cuerpo y la tipografía
  institucional visible en el encabezado. No reduzca el texto a una presentación
  compacta ni cambie la distribución a bloques Markdown.
- Separa la planificación principal, las adaptaciones y la bibliografía en páginas
  distintas mediante saltos de página, evitando que todo el contenido quede
  comprimido en una sola tabla o en solo 4 páginas.
- La destreza, el criterio y el indicador oficial deben mantenerse como texto
  curricular, sin negritas adicionales ni reformulación.
- Bibliografía y firmas elaborada, revisada y aprobada.

Usa todos los datos completos de PLANES y contenido_ampliado. No omitas ejemplos,
procedimientos, respuestas, consignas, criterios ni ajustes por llenar menos
espacio. Deja únicamente los datos institucionales variables —número, título de
unidad y bloque— definidos para cada plan. Los documentos deben quedar listos
para revisión y firma.

Crea `scripts/generar_docs_planificaciones.py`, guarda los archivos en
`documentos/planificacion-NN-tema.docx`, crea `documentos/README.md` con los 24
enlaces y ejecuta el generador. Verifica que existan exactamente 24 DOCX y que
cada archivo pueda abrirse con python-docx y contenga los títulos institucionales,
la estructura de planificación y la adaptación curricular.
```

---

## Datos de las 24 planificaciones

| N.º | Tema | Asignatura | Curso | Destreza |
|---:|---|---|---|---|
| 01 | Aplicaciones de las leyes de Newton | Física | 3ero BGU | CN.F.5.1.19 |
| 02 | Método de eliminación gaussiana | Matemática | 2do BGU | M.5.1.10 |
| 03 | Método de Cramer | Matemática | 3ero BGU | M.5.1.18 |
| 04 | Factorización por agrupación de términos | Matemática | 10mo EGB | M.4.1.33 |
| 05 | Multiplicación y división en notación científica | Matemática | 10mo EGB | M.4.1.34 |
| 06 | Movimiento rectilíneo uniforme (MRU) | Física | 1ero BGU | CN.F.5.1.1 |
| 07 | Movimiento circular uniforme (MCU) | Física | 2do BGU | CN.F.5.1.12 |
| 08 | Primera ley de Newton: ley de la inercia | Física | 1ero BGU | CN.F.5.1.16 |
| 09 | Segunda ley de Newton | Física | 2do BGU | CN.F.5.1.17 |
| 10 | Segunda ley de Kepler (ley de las áreas) | Física | 3ero BGU | CN.F.5.4.2 |
| 11 | Movimiento rectilíneo uniformemente variado (MRUV) | Física | 1ero BGU | CN.F.5.1.1 |
| 12 | Caída libre y lanzamiento vertical | Física | 1ero BGU | CN.F.5.1.1 |
| 13 | Tercera ley de Newton: acción y reacción | Física | 1ero BGU | CN.F.5.1.19 |
| 14 | Factorización por factor común monomio | Matemática | 10mo EGB | M.4.1.33 |
| 15 | Factorización por diferencia de cuadrados | Matemática | 10mo EGB | M.4.1.33 |
| 16 | Suma y resta en notación científica | Matemática | 10mo EGB | M.4.1.34 |
| 17 | Ley de gravitación universal | Física | 3ero BGU | CN.F.5.4.2 |
| 18 | Primera ley de Kepler | Física | 3ero BGU | CN.F.5.4.2 |
| 19 | Fuerza centrípeta en curvas y peraltes | Física | 2do BGU | CN.F.5.1.12 |
| 20 | Sistemas de ecuaciones 2x2 por sustitución | Matemática | 2do BGU | M.5.1.6 |
| 21 | Suma de matrices y producto por escalar | Matemática | 2do BGU | M.5.1.15 |
| 22 | Función cuadrática: vértice y gráfica | Matemática | 3ero BGU | M.5.1.31 |
| 23 | Progresiones aritméticas | Matemática | 2do BGU | M.5.1.55 |
| 24 | Probabilidad con combinaciones | Matemática | 3ero BGU | M.5.3.11 |

---

## Código que genera los 24 README

El contenido de las 24 planificaciones está separado del formato para que sea
fácil revisarlo y corregirlo:

- `scripts/datos_planificaciones.py`: datos, destrezas, NEE, bibliografía y las
  24 planificaciones.
- `scripts/contenido_ampliado_1.py`, `_2.py` y `_3.py`: contexto, indicadores
  contextualizados, ejemplo de clase, ejercicio de evaluación y ajustes de la NEE
  para cada plan.
- `scripts/contenido_ampliado.py`: consolida el contenido ampliado y define los
  ajustes de la NEE por momento.
- `scripts/generar_planificaciones.py`: validación y renderizado de los
  `README.md`.
- `scripts/generar_docs_planificaciones.py`: genera los 24 documentos DOCX con
  la estructura institucional utilizada en los PDFs de las planificaciones 1 a
  10. Los documentos quedan en `documentos/`.

Para regenerar todo:

```bash
python scripts/generar_planificaciones.py
```

El generador comprueba, antes de escribir:

1. Que existan exactamente 24 planes y los ids del 1 al 24.
2. Que no haya dos temas repetidos (normaliza tildes y signos).
3. Que cada destreza esté registrada con su texto literal.
4. Que cada plan tenga todos los campos obligatorios.
5. Que las listas de actividades, recursos, indicadores y rúbrica no estén vacías.
6. Que exista bibliografía para la combinación asignatura/curso.
7. Que los períodos indiquen 45 minutos.
8. Que cada plan tenga contexto, indicadores contextualizados, ejemplo de clase y
   ejercicio de evaluación con enunciado, pasos, respuesta y consigna.
9. Que cada NEE tenga ajustes para experiencia, reflexión, conceptualización,
   aplicación, recursos e indicadores.

Si alguna validación falla, no escribe archivos y muestra la lista de errores.

---

## Lista de verificación antes de subir los cambios

- [ ] Hay 24 carpetas `planificacion-NN-...` y cada una tiene `README.md`.
- [ ] El índice `planificaciones/README.md` enlaza a los 24 archivos.
- [ ] Todos los temas son distintos.
- [ ] Todas las destrezas están escritas de forma literal y con su código.
- [ ] Todos los planes dicen “Dos periodos de 45 minutos”.
- [ ] Todos incluyen Experiencia, Reflexión, Conceptualización y Aplicación.
- [ ] La conceptualización tiene contexto y un ejercicio resuelto completo.
- [ ] Los indicadores de logro tienen contexto y son observables.
- [ ] La evaluación tiene un ejercicio resuelto distinto de la experiencia y la
      aplicación, además de una consigna para el estudiante.
- [ ] Todos incluyen evaluación, técnica, instrumento y rúbrica.
- [ ] Las adaptaciones ajustan experiencia, reflexión, conceptualización,
      aplicación, recursos e indicadores; no ajustan la destreza.
- [ ] La bibliografía y las firmas están completas.
- [ ] No hay caracteres dañados (por ejemplo, `Ã`, `Â` o `�`).
- [ ] `python scripts/generar_planificaciones.py` se ejecuta sin errores.
