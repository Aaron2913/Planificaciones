# Reporte final de corrección DOCX

## Cambios realizados

- Auditoría creada en [auditoria_pdfs.md](auditoria_pdfs.md).
- Comparación creada en [diferencias.md](diferencias.md).
- El generador usa la plantilla `Formato PLAN DE CLASE 8vo.docx`.
- Se agregó el logo institucional real a los 24 documentos.
- Se normalizaron las fuentes a Calibri 11 pt en el contenido.
- Se normalizaron títulos y encabezados institucionales.
- Las fases de clase usan rótulos en negrita y viñetas reales.
- La rúbrica se genera como tabla real dentro de la evaluación.
- Los criterios e indicadores oficiales se mantienen literales.
- Se agregó validación automática al generador:
  - fuentes fuera de Calibri/Times New Roman;
  - tamaños fuera de 9, 11, 12 y 14 pt;
  - marcadores de texto incompleto.
- Se regeneraron los 24 DOCX y los 24 README.

## Archivos modificados

- `scripts/generar_docs_planificaciones.py`
- `auditoria_pdfs.md`
- `diferencias.md`
- `PROMPT_MAESTRO.md`
- `documentos/`
- `planificaciones/`

## Validaciones cumplidas

- 24 documentos DOCX encontrados.
- 24 documentos con el logo institucional.
- 24 documentos validados por el generador.
- 24 README regenerados.
- Criterios e indicadores oficiales presentes en los documentos.

## Casillas que todavía no pueden afirmarse como idénticas

- El número de páginas de los PDFs originales no coincide con el número de
  páginas de los DOCX convertidos.
- La adaptación curricular de los PDFs contiene más bloques y mayores
  descripciones por fase que los datos actuales.
- Las tablas reales de rúbrica conservan el formato del modelo original
  como tabla anidada, pero su posición puede seguir variando según Word.
- La comparación visual exhaustiva página por página no pudo automatizarse
  como una comparación de píxel porque no existe LibreOffice en el entorno;
  sí se usó Word COM para contar páginas y generar PDFs de comparación.
