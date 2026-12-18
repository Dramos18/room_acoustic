# Inventario de las sugerencias del capítulo 7 (2026-12-18, 17:10)

Respuesta a la pregunta «¿130 o unas 330 sugerencias?». Ninguna propuesta
se eliminó, sobrescribió ni regeneró con otro contenido.

## 1. Un solo conjunto de cambios, contado de tres maneras

Todo sale de la misma especificación de redacción
(`herramientas/edits_a.py`, que contiene los textos de
`CAPITULO_7_REVISION.md`), aplicada a la misma lectura del Google Doc
(revisión `AIABs5-LrtllAPkdMVc80…OZs`, la vigente a las 17:10).

| Conteo | Lote sin agrupar | Lote agrupado (el que se iba a enviar) |
|---|---|---|
| Operaciones de la API (borrar + insertar) | **326** (150 + 176) | **130** (57 + 73) |
| Puntos de cambio que Google Docs mostraría como sugerencias | 187 | 81 |
| Archivo | `herramientas/operaciones/cap7_lote_a_sin_agrupar_326.json` | `herramientas/operaciones/cap7_lote_a_agrupado_130.json` |

- **Las ~330 son las 326 operaciones de la primera generación**, que
  cambiaban palabra por palabra. No son un conjunto distinto ni un trabajo
  anterior perdido.
- **Las 130 son las mismas modificaciones**, con los cambios separados por
  una o dos palabras unidos en una sola sugerencia, para que la revisión en
  Google Docs sea legible. Ambos lotes producen exactamente el mismo texto
  final; el script lo comprueba en cada párrafo.
- Las cifras de este cuadro se reprodujeron el 2026-12-18 a las 17:10 sobre
  la misma lectura.

## 2. Contenido del lote A (texto)

Unas 40 intervenciones de redacción: introducción del capítulo; 7.1
(párrafo inicial, dos celdas y una fila de la Tabla 1, párrafo final); 7.2
(dos párrafos y un párrafo nuevo); 7.3 (párrafo, dos celdas de la Tabla 2,
párrafo nuevo); 7.4 (título, dos párrafos, eliminación de las cuatro
viñetas, marcador de la Figura 1 sustituido por la leyenda, la fuente y el
párrafo de objetivos); 7.4.1 (párrafo, tres celdas de la Tabla 3, párrafo
nuevo); 7.4.2 (dos párrafos, leyenda de la Figura 2, nota de pendientes,
leyenda de la Figura 3); 7.4.3 (cinco celdas de la Tabla 4, eliminación
del marcador del Gantt); 7.4.3.1, 7.4.3.3 y 7.4.3.4 (párrafos, leyenda de
la Figura 4, dos celdas de la Tabla 5, leyenda de la Figura 5 y retiro de
la figura anterior de pruebas).

## 3. Lo que todavía no está preparado como operaciones (lote B)

Se genera después de aplicar el lote A, porque depende de los índices
resultantes:
- Estilos: el cuerpo de 7.2 de «Título 2» a texto normal; la introducción
  del capítulo y los párrafos nuevos, sin estilo de título ni viñeta;
  leyendas sin cursiva.
- Inserción de las imágenes de las Figuras 1, 2 y 5 (PNG públicos en la
  rama, commit `8dd0491`).
- Notas al pie: nota nueva del Manual de Frascati; páginas en las notas de
  Hernández Sampieri (p. 6, 92, 152-154) y Sommerville (p. 32-33).
- Filas nuevas: R y Dc en la Tabla 2; pruebas de regresión en la Tabla 5.

## 4. Estado

| Estado | Cantidad |
|---|---|
| Preparadas (lote A) | 130 operaciones / 81 puntos de cambio |
| Preparadas (lote B) | Pendiente de generar (≈ 10 intervenciones) |
| Enviadas como sugerencias al Google Doc | **0** |
| Aceptadas en el Google Doc | **0** |

Dos intentos de escritura (16:50 y 17:10, modo sugerencia, con la revisión
exacta) fueron rechazados con «Permission denied». El documento no cambió.

## 5. Ajuste necesario antes de aplicar (instrucción del 2026-12-18, 17:06)

El párrafo propuesto para 7.4 describe el OE3 solo como «informe técnico
sobre la usabilidad y la precisión» y el OE4 como «personalización del
análisis». Con la formulación aprobada vigente (OE3: validar mediante
mediciones reales; OE4: ajustar parámetros, modelos de cálculo y formatos
de salida), esa redacción ocultaría lo que no se ejecutó. En la
consolidación se reemplaza por una versión que cita cada objetivo tal como
está aprobado y declara qué parte se atiende y cuál no (OE3: validación con
mediciones no realizada; OE4: modelos fijos —Sabine y Eyring siempre— y un
solo formato de salida, PDF). Este ajuste se registra aquí y no se ha
aplicado a los archivos anteriores, que se conservan.
