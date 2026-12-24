# Traspaso del trabajo en el documento de grado (24-dic-2026)

Este archivo sirve para que cualquiera de los dos autores, o su asistente, retome el trabajo en el Google Doc maestro. Los archivos de esta carpeta son:

- `Informe_auditoria_sugerencias_2026-12-20.md`: informe de la auditoría de sugerencias. La sección K resume los cambios del 22 y 23 de diciembre.
- `Auditoria_sugerencias_Room_Acoustic_2026-12-20.xlsx`: inventario por sugerencia, conflictos, lotes e intervenciones. La hoja L_Formato_22_23dic resume los cambios del 22 y 23 de diciembre.

## Fuentes

- Documento maestro: https://docs.google.com/document/d/1VGd8Wu0TrkfYjvdgiXQ3iOFWhgYV9s-VshYOKDywAUM/edit
- Norma de formato: NTC 1486:2022, resumida en `../ACADEMIC_STANDARDS.md`.

## Reglas

1. Trabajar solo en modo sugerencia. No aceptar ni rechazar sugerencias existentes sin acuerdo de ambos autores.
2. No modificar los objetivos (general, OE3, OE4); su redacción espera la decisión del director o del comité.
3. No hacer commits, push ni merges sin autorización. No tocar `feat/criterios-tr-ntc4595` ni el PR #32.
4. No presentar la corrección D-022 como implementada ni los criterios del PR #32 como integrados.
5. Distinguir entre implementado, documentado, verificado, probado y validado.
6. No usar en la tesis referencias internas del repositorio (rutas, códigos D-xx, nombres de archivo).
7. Detenerse ante decisiones académicas reservadas o contradicciones sin evidencia.
8. Verificar cada edición; no usar Ctrl+A dentro del documento.

## Estado

- **Capítulo 7:** auditado y corregido; sus sugerencias ya se aceptaron.
- **Capítulo 8:** reestructurado el 22-dic en modo sugerencia.
  - Títulos por nivel; los de nivel 3 y 4 van en línea propia.
  - Tabla 12 de resumen y fichas técnicas en los Anexos A, B y C.
  - Los 23 tipos de salón se resumen en el cuerpo y el detalle va en anexo.
  - El numeral 8.3 tiene solo estructura y notas, sin cifras preliminares.
- **Formato del 23-dic**, en modo sugerencia y verificado por API:
  - 80 leyendas en Arial 12, con negrita solo en «Tabla N.» o «Figura N.».
  - Líneas de fuente en Arial 12 sin negrita.
  - 54 párrafos del capítulo 8 con interlineado sencillo y 12 pt antes y después.
- **Sugerencias residuales inocuas**, que pueden rechazarse: `27j0prkemsz0`, `4iiv47k4s6xi` y `bj6q92z79ig1`.
- **Sugerencias abiertas de Daniel:** la cursiva (`r3jd…`) y el cambio de «Tabla 21 de la NTC 4595:2025» en 8.2.4.

## Pendientes, en este orden

1. Revisar entre ambos las sugerencias abiertas del capítulo 8 y aceptarlas por lotes.
2. Completar el formato NTC 1486 que falta:
   - numeral de capítulo «8» frente a «8.»;
   - repetir la fila de encabezado y poner «(Continuación)» en tablas que pasan de página;
   - alineación de tablas;
   - renumeración global de tablas;
   - Tabla 1 duplicada y figuras con número de campo.
3. Resolver las notas pendientes del capítulo 8:
   - figuras por colocar o actualizar;
   - aval del director para las decisiones 4 y 5;
   - resultados de la verificación matemática y de la prueba de usabilidad;
   - licencia de distribución;
   - filas OE3 y OE4 de la Tabla 22, una vez se decida la redacción de los objetivos.
