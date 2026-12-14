# Reporte de corrección final

## Cambios realizados

- Se reemplazó el generador DOCX por una versión basada en la plantilla
  institucional `Formato PLAN DE CLASE 8vo.docx`.
- Se añadieron funciones únicas para etiquetas, párrafos y viñetas.
- Se normalizó el cuerpo a Calibri 11 pt.
- Se normalizó el encabezado institucional a Times New Roman.
- Se corrigió el nombre del docente a `Lic. Allyson Campoverde Gaona`.
- Se corrigió el área física a `Ciencias Naturales`.
- Se corrigieron los períodos a `Dos periodos de 40 minutos`.
- Se corrigieron unidad, bloque, tema, subtemas y objetivo en sus casillas.
- Se añadió una tabla real de cotejo con `CRITERIO`, `SI`, `EN PROCESO` y `NO`.
- Se repiten las actividades completas en las adaptaciones curriculares.
- Se corrigieron las firmas institucionales.
- Se completaron las bibliografías con el orden del PDF modelo y URLs conocidas.
- Se eliminó el uso de página completa como Markdown; los DOCX conservan tablas.
- Se mantienen 24 DOCX y 24 README.

## Archivos modificados

- `scripts/generar_docs_planificaciones.py`
- `scripts/generar_planificaciones.py`
- `scripts/datos_planificaciones.py`
- `auditoria_formato.md`
- `README.md`
- `PROMPT_MAESTRO.md`
- `documentos/`
- `planificaciones/`

## Imágenes faltantes

- No se encontraron imágenes del texto del estudiante ni recortes de las páginas
  45 y 53 dentro de `assets/`.
- La referencia a las páginas del texto se conserva en el DOCX:
  página 45 para conceptualización y página 53/ejercicios 38–41 para aplicación.

## URLs que no estaban verificadas en los PDFs

- Física 1, Matemática 10 y Matemática 3: se conservó una URL de texto conocida
  solo cuando estuvo disponible en los PDFs revisados; no se creó una URL falsa.

## Casillas no comparables pixel a pixel

- El número de páginas del PDF modelo sigue dependiendo de Word y de los saltos
  naturales. Plan 7 y Plan 12 se convirtieron con Word COM y quedaron preparados
  en `comparacion_pdf/`.
- La correspondencia exacta entre todas las páginas requiere capturar las páginas
  del texto del estudiante y las imágenes originales que no están en el repositorio.
