# Planificaciones de clase 2026

Repositorio de **24 planificaciones de clase** para la Unidad Educativa “Cristo
Rey”, elaboradas como parte de las prácticas de la carrera Pedagogía de las
Ciencias Experimentales de la Matemática y Física de la Universidad Técnica de
Manabí.

Cada plan está pensado para **dos períodos de 45 minutos**, tiene un tema
distinto y mantiene la estructura institucional de datos informativos,
planificación, adaptaciones curriculares, bibliografía y firmas. Incluye contexto
y ejercicio resuelto en la conceptualización, indicadores contextualizados y un
ejercicio de evaluación resuelto, distinto de la experiencia y de la aplicación.

## Contenido

- [Índice de las 24 planificaciones](planificaciones/README.md)
- [Prompt maestro para generar o completar planificaciones](PROMPT_MAESTRO.md)
- [Generador de los archivos Markdown](scripts/generar_planificaciones.py)
- [Datos editables de las planificaciones](scripts/datos_planificaciones.py)
- [Contenido ampliado de las planificaciones](scripts/contenido_ampliado.py)
- [Documentos DOCX institucionales](documentos/README.md)
- [Generador de los documentos DOCX](scripts/generar_docs_planificaciones.py)

## Cómo regenerar los archivos

```bash
python scripts/generar_planificaciones.py
```

El generador valida que existan 24 planes, que los temas no se repitan, que cada
destreza tenga su texto literal, que cada plan tenga contexto, ejemplo de clase,
ejercicio de evaluación y adaptaciones por momento, y que no falten campos
obligatorios.

## Estructura

```text
.
├── README.md
├── PROMPT_MAESTRO.md
├── scripts/
│   ├── datos_planificaciones.py
│   ├── contenido_ampliado.py
│   ├── contenido_ampliado_1.py
│   ├── contenido_ampliado_2.py
│   ├── contenido_ampliado_3.py
│   └── generar_planificaciones.py
└── planificaciones/
    ├── README.md
    ├── planificacion-01-aplicaciones-de-las-leyes-de-newton/
    │   └── README.md
    └── ... (24 carpetas en total)
```
