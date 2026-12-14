# Diferencias detectadas entre el DOCX generado y los PDFs oficiales

1. El generador usa un DOCX reconstruido con varias tablas propias en vez de
   reutilizar visualmente la matriz compleja de los PDFs.
2. Se usan fuentes y tamaños mezclados (Arial/Times New Roman y 8.0–9.2 pt) en
   lugar de Calibri 11 pt para el cuerpo.
3. `clear_template()` elimina el formato original de las celdas y puede romper
   la disposición visual de la plantilla.
4. Las etiquetas se incluyen como texto plano dentro de cadenas con `\n`.
5. Las viñetas se escriben con caracteres `-` o `•` en vez de párrafos con
   propiedades reales de Word.
6. La rúbrica no se representa mediante una tabla visual completa.
7. Unidad y bloque pueden aparecer pegados en una celda no dividida.
8. Se agregaron rótulos no presentes como bloques separados: contexto, ejemplo
   resuelto en clase y ajustes específicos.
9. Los saltos se imponen artificialmente antes de adaptación y bibliografía.
10. La adaptación concentra definición, características y apoyos en una sola
    celda.
11. Los DOCX completos no se representan con el número de páginas de los PDFs.

## Correcciones aplicadas

- Se eliminó el uso de tamaños y fuentes mezclados en las celdas; el cuerpo
  quedó normalizado a Calibri 11 pt y los títulos principales a sus tamaños
  institucionales.
- Se insertó el logo real en la celda superior izquierda.
- Las fases principales usan rótulos en negrita y viñetas reales.
- Se creó una tabla real dentro de la celda de evaluación para la rúbrica.
- Se retiraron rótulos ajenos como "Contexto", "Ejemplo resuelto en clase",
  "Ejercicio resuelto" y "Consigna para el estudiante" de los flujos narrativos.
- Se separaron las secciones de adaptación y bibliografía mediante saltos
  naturales.
- Se añadió validación automática de fuentes, tamaños y marcadores vacíos.

## Resultado de paginación medido

| Plan | PDF original | DOCX convertido |
|---:|---:|---:|
| 01 | 13 | 7 |
| 02 | 9 | 6 |
| 03 | 11 | 6 |
| 04 | 13 | 7 |
| 05 | 13 | 7 |
| 06 | 11 | 6 |
| 07 | 9 | 7 |
| 08 | 13 | 7 |
| 09 | 9 | 6 |
| 10 | 10 | 6 |

La paginación todavía no es idéntica. La causa principal es el contenido,
diagrama de adaptación y distribución por páginas de los PDFs oficiales,
que difieren entre sí y no están codificados en los datos actuales con el mismo
nivel de detalle.
