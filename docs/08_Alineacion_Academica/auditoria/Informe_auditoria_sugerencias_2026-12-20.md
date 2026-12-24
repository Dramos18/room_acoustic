# Auditoría de las sugerencias pendientes — Room Acoustic (20-dic-2026)

Solo lectura. No se aceptó, rechazó ni creó ninguna sugerencia, y no se editó el Google Doc. En el repositorio no hubo commits, push ni cambios: la rama `docs/cap7-metodologia` sigue en `12a2559` y `feat/criterios-tr-ntc4595` no se tocó.

Este informe va con el libro `Auditoria_sugerencias_Room_Acoustic_2026-12-20.xlsx`, que contiene el inventario completo y las matrices. Cada apartado indica en qué hoja está su detalle.

Marcas usadas para el origen de cada dato:
- **[V]**: verificado por la API o en la interfaz el 20-dic.
- **[R]**: antecedente reportado en la documentación del repositorio.
- **[I]**: inferencia.

> **Nota de corrección y estado (20-dic-2026, 17:25)**
> - La auditoría inicial atribuyó por error a Emanuel todas las sugerencias abiertas.
> - Una revisión posterior de la API identificó 18 sugerencias de DANIEL JOSUE RAMOS SANDOVAL.
> - Esta corrección no cambia el contenido de ninguna sugerencia ni las recomendaciones, riesgos, dependencias u orden de los lotes.
> - El Lote L0 se ejecutó y verificó de forma aislada (detalle en el apartado H).

## Intervención del 21-dic-2026: capítulo 7 (L1, L2 y L-DEC)

Se intervino el documento maestro con la autorización del 21-dic. Cada sugerencia se evaluó por su contenido frente al código y a los documentos de control antes de decidir, y los cambios se aplicaron en siete grupos (G1 a G7, por sección). Después de cada grupo se comprobó por API que el texto y las marcas del documento coincidían exactamente con el resultado esperado, y se releyó la sección. El detalle de cada ID (decisión, hora, motivo, dependencias y verificación) está en la hoja **K_Intervencion_21dic**. Las versiones anteriores de este informe y del libro se conservan aparte (v1 inicial y v2 previa al 21-dic).

**[V] Resultado:**
- **104 de los 106 IDs del capítulo 7 en alcance fueron aceptados.** Ninguno se rechazó: no se encontró ninguno que contradijera la evidencia.
  - Quedan pendientes `s2ffddhrl7xc` (leyenda de una figura afectada por T2) y `491iizvuedxt`.
  - `491iizvuedxt` quedó sin anclaje al aceptarse `g8ww2kx6v3hz`: la API la sigue mostrando abierta, pero no tiene tarjeta en la interfaz ni efecto en el texto.
- **Conflicto `dg54o78q8pec` / `eqpv0or2m3qp`:** se aceptaron en el orden previsto y el contenido quedó íntegro. El párrafo «Para obtener y procesar esta información…» quedó en Título 2, como se había anticipado, y el párrafo «Los resultados del software dependen…» quedó en Calibri 11. Se corrigió con dos sugerencias de formato nuevas, que se aceptaron: `23hllhah6pi7` (Texto normal, Arial 12, interlineado 1 y 12 pt antes y después) y `4j6mxo58lm3w` (Arial 12). Resultado verificado por API: todo 7.2 está en Texto normal.
- **Los otros cuatro grupos superpuestos** se aceptaron en el orden documentado, sin pérdidas ni duplicaciones. La Figura 3 tiene una sola imagen (la limpia), con su título y su fuente.
- **Sugerencias nuevas** (7 en total):
  - Aceptadas (3): las dos de formato ya mencionadas y `7bjpw1dz139q`, que quita un enlace automático `http://salones.py` creado en la fila R de la Tabla 2.
  - Rechazada (1): `u5ykoem1a6l8`, una sugerencia propia creada por «Copiar formato» que habría quitado la fuente explícita de un párrafo.
  - Abiertas para revisión de los autores (3):
    - `hye9h3v8geyo`: «se publicará en el repositorio del proyecto» pasa a «está disponible en el repositorio público del proyecto», porque el repositorio ya es público.
    - `tieiaw1lzgcs` y `af6v4yczhy3u`: precisan que el ᾱ fijo se usa solo en la constante de la sala, porque el modelo de Eyring sí calcula ᾱ = A/S a partir de los materiales.
- **Sin cambios:** objetivos, asteriscos y notas de las Tablas 3 y 4, T2 y capítulo 8.

**[V] Recuento global** (API, 21-dic, 09:20):

| Estado | Total | Emanuel | Daniel |
|---|---|---|---|
| Abiertas | 54 (51 del inventario + 3 nuevas) | 36 | 18 |
| Aceptadas | 182 | 109 | 73 |
| Rechazadas | 29 | 18 | 11 |
| **Total** | **265** (258 + 7 nuevas) | | |

De los 156 IDs del inventario, 105 están aceptados (`wy83bfz31maf` y los 104 de esta intervención) y 51 siguen abiertos: 33 de Emanuel y 18 de Daniel.

**Contradicciones encontradas fuera del documento** (no se corrigieron porque el repositorio no se toca):
- EVIDENCE_MATRIX da el OE1 por «cumplido como verificación matemática», pero PLAN_DE_PRUEBAS y la Tabla 5 indican que la verificación matemática está POR REALIZAR.
- Los textos insertados en el capítulo 8 por `ys1t3mhlbc3p` e `ik3gyx2yo17w` no tienen fuente explícita, así que se mostrarían en Calibri 11. Esto debe revisarse al intervenir el capítulo 8.

## A. Resumen ejecutivo

> Los datos de este apartado corresponden al estado posterior al Lote L0 (20-dic). Para el estado actual, ver la sección anterior.

- **[V] Recuento global** (API, después del Lote L0):

  | Estado | Sugerencias |
  |---|---|
  | Abiertas | 155 |
  | Aceptadas | 75 |
  | Rechazadas | 28 |
  | **Total** | **258** |

- **[V] Autoría de las sugerencias abiertas:**

  | Autor | Abiertas tras L0 (155) | Al inicio de la auditoría (156) |
  |---|---|---|
  | EMANUEL ANTONIO MONTILLA VILLANUEVA | 137 | 138 |
  | DANIEL JOSUE RAMOS SANDOVAL | 18 | 18 |

  La diferencia en las de Emanuel es `wy83bfz31maf`, que era suya y ya fue aceptada.

- **[V] Las 18 sugerencias de Daniel:**
  - Objetivos: `1no60p3eypu7`, `tibxa4r5q532` y `2r3conjimj7g`.
  - Títulos del capítulo 8: `x4v41jowrbyj`, `s3775ymcurlt`, `qwj2sl915dzr` y `5p92qas712fw`.
  - Leyendas de las Figuras 7 a 13: `x8u0qqyap34d`, `jyje8kwaapsz`, `4jeheh33q2cy`, `oh55vzrtpkc6`, `8bll4wd3kuu9`, `gj4qalypwowu` y `aafygtb0ziqd`.
  - Otras: `r3jd79mjqgw`, `cmk7aswwd5s5`, `z4su8hhhw68` y `f08cqsy0ifwa`.

- **[V] Estado inicial de la auditoría:** el documento tenía 258 sugerencias, de las cuales 156 estaban abiertas, 74 aceptadas y 28 rechazadas.
- **[V] Las 156 abiertas se localizaron** en el cuerpo o en las notas al pie. No quedó ninguna sin ubicar.
- **[V] Lote L0:** `wy83bfz31maf` (autor: Emanuel) fue aceptada el 20/12/2026 a las 17:23, hora de Bogotá, por Emanuel, y verificada por API.
- **[V]** El panel de comentarios tiene 156 hilos abiertos, todos de sugerencias. No hay comentarios abiertos sin sugerencia.
- **Recomendación preliminar** (no es una aprobación):

  | Recomendación | IDs |
  |---|---|
  | Aceptar | 92 |
  | Revisar conjuntamente | 47 |
  | Requiere decisión | 13 |
  | Mantener pendiente | 4 |
  | Rechazar | 0 |

- **Riesgo:**

  | Nivel | IDs |
  |---|---|
  | Crítico | 4 (los 3 objetivos y el prompt pegado si no se elimina) |
  | Alto | 24 |
  | Medio | 45 |
  | Bajo | 83 |

- **Lo más urgente (resuelto en L0): [V] había un prompt de trabajo pegado como texto base al final del capítulo 8**, que empezaba «Retoma el trabajo de grado Room Acoustic…». Su eliminación (`suggest.wy83bfz31maf`) no dependía de ninguna otra sugerencia; se aceptó y verificó el 20-dic.
- **Conflicto principal ([V] rangos, [I] efecto del orden):** `dg54o78q8pec` y `eqpv0or2m3qp` proponen estilos opuestos para el mismo párrafo de 7.2 (índice 58188): Título 2 frente a Texto normal. El orden seguro es aceptar primero dg54 y después eqpv, y luego comprobar el estilo.
- **Otros cuatro grupos superpuestos ([V]):** en cada uno, una sugerencia posterior elimina texto que insertó otra anterior.
  - `232gyc8ahmf3` y `ecx40kuw8ym1`.
  - `oednu0idqr9d`, `cyweqxvlu3c9` y `26ux2qsog9w5`.
  - `wy3ilpel99u6`, `mvb6pp4qlql6` y `ybbohuxk8ku`.
  - `g8ww2kx6v3hz`, `491iizvuedxt` y `wispbys6cco1`.
- **Objetivos:** requieren decisión expresa del usuario y, si corresponde, validación del comité. No entran en ningún lote. De esa decisión dependen también:
  - siete sugerencias del capítulo 7 (los asteriscos y las notas de las Tablas 3 y 4);
  - la fila OE3/OE4 de la síntesis del capítulo 8;
  - la frase de la Introducción sobre «mediciones reales».

## B. Inventario maestro

Está en la hoja **B_Inventario**: 156 filas, una por ID, con los 21 campos pedidos. El texto original y el propuesto se recortan a partir de 900 caracteres, y la celda indica cuántos caracteres se omitieron.

## C. Resumen por componente

Está en la hoja **C_Por_componente** y se calcula con fórmulas a partir del inventario. Cada ID cuenta en una sola categoría, la principal.

| Componente | IDs |
|---|---|
| Preliminares | 0 |
| Capítulos 1-6 (objetivos) | 3 |
| Capítulo 7 | 90 |
| Capítulo 8 | 27 |
| Bibliografía | 3 |
| Anexos | 0 |
| Tablas | 5 |
| Figuras | 11 |
| Notas | 9 |
| Formato | 8 |

## D. Matriz de conflictos y dependencias

Está en la hoja **D_Conflictos**, con 12 casos.

**dg54 / eqpv ([V]):**
- **dg54o78q8pec** hace tres cosas:
  - elimina «Las técnicas empleadas fueron»;
  - inserta el párrafo nuevo «Los resultados del software dependen… 8.2.1.4.» (índice 58005) y «Para obtener y procesar esta información se emplearon cinco técnicas:»;
  - al partir el párrafo, deja en 58188 una sugerencia de estilo HEADING_2 (id `h.dyifauuah4mi`, justificado, 12 pt antes).
- **eqpv0or2m3qp** pone 6 párrafos de 7.2 en NORMAL_TEXT, incluido el 58188. Además aplica formato de carácter en 35 tramos, seis de ellos sobre texto que inserta dg54, y cambia la lista de las tres fuentes.

Aceptar una no elimina ni duplica el texto de la otra. Lo que sí puede cambiar es el estilo final:
- **[I]** Si se acepta eqpv primero, aceptar dg54 después puede devolver el párrafo a Título 2, y aparecería en la tabla de contenido.
- Si se rechaza dg54, se pierden sus dos textos.

Secuencia segura:
1. dg54.
2. Las inserciones del mismo párrafo: 4npw, 5hej, 4dw8, mez0, hsdi, 4bpg, e3xs, kykk y jdil.
3. eqpv.
4. Comprobar por API que el párrafo 58188 quedó en Texto normal.

Si es posible, conviene probar esta secuencia antes en una copia del documento.

**Figura 3 ([V]):** `hwob189i52uu` es una sola sugerencia que elimina la imagen `i.0` e inserta `kix.2c5gb0a3go8o` en el mismo párrafo.
- **Archivo:** la imagen insertada es `F-C7-03_kanban_limpia.png`, y en el repositorio se conserva también `F-C7-03_kanban_original.png`.
- **Tamaño:** la nueva mide 498,6 × 175 pt; la original, 498,6 × 174,55 pt.
- **Leyenda y fuente:** «Figura 3. Tablero Kanban del desarrollo del software» y «Fuente: elaboración propia».
- **Resultado:** al aceptarla queda una sola imagen.
- **Sugerencias de la leyenda y la fuente:** 52wr, 5485, kffl, ml5t y jzo8. Son compatibles entre sí.

## E. Decisiones que requieren al usuario

Están en la hoja **E_Decisiones** (DEC-01 a DEC-13). Las principales:
- objetivos (OG, OE3 y OE4) y la frase de la Introducción;
- traslado de la Tabla 1 antigua y de tres figuras del capítulo 7 (T2);
- numeración de figuras entre los capítulos 7 y 8 (T3);
- criterio de la prueba de usabilidad;
- asteriscos en la Figura 1;
- el dato «0,24 fijo» del capítulo 8 (T6).

D-022 y el PR #32 quedan registrados como decisiones del equipo, fuera de esta auditoría.

## F. Contraste documental y técnico

Está en la hoja **F_Contraste**. No hay contradicciones nuevas entre las sugerencias y el repositorio, salvo estas:
- **[V]** El capítulo 8 afirma un «coeficiente medio fijo (0,24)», pero `salones.py` tiene valores de 0,20 a 0,25.
- **[V]** La propuesta de OE4 menciona Excel, y el software solo genera PDF.
- **[V]** La Introducción mantiene la validación con «mediciones reales», que no existen.

Cómo quedan los puntos de control:
- **D-022:** el código no lo implementa y la nota de la Tabla 2 lo dice.
- **OE3:** sin mediciones ni informe formal.
- **OE4:** parcial.
- **OE1:** sin validación experimental.
- **OE2:** sin usabilidad formal.
- **PR #32:** sin integrar en master.
- **Regresión de la Tabla 5:** no automatizada y descrita como prueba de estabilidad, no de exactitud.

La redacción sugerida respeta todos estos puntos, salvo en lo que depende de los objetivos.

## G. Riesgos

El nivel de cada ID está en la columna R de B_Inventario. El alcance ampliado está en la hoja **G_Pendientes_ampliados**, clasificado así:
- problemas sin sugerencia;
- comentarios abiertos;
- recomendaciones anteriores pendientes;
- cambios ya ejecutados;
- antecedentes reportados.

Problemas sin sugerencia más importantes ([V]):
- En el capítulo 7 quedan, en la vista aceptada, tres leyendas «Figura .» sin número, la Tabla 1 antigua y notas de edición.
- En el capítulo 8 quedan al menos ocho notas de edición y la marca «[PENDIENTE: ajustar las filas OE3 y OE4…]».

## H. Secuencia propuesta por lotes

Está en la hoja **H_Lotes**. No se propone aceptar las 156 a la vez.

| Lote | Contenido | Condición |
|---|---|---|
| L0 | `wy83bfz31maf` (eliminar el prompt pegado) | **Ejecutado y verificado** el 20/12/2026 a las 17:23 (Bogotá); aceptado por Emanuel |
| L1 | 69 IDs del capítulo 7 sin superposición | **Ejecutado el 21-dic:** 68 aceptados; `s2ffddhrl7xc` pendiente (T2) |
| L2a–L2j | Grupos del capítulo 7 con superposición | **Ejecutado el 21-dic** en el orden indicado; `491iizvuedxt` sin anclaje |
| L-OBJ | Objetivos y sus notas dependientes | Decisión del usuario y del comité |
| L-DEC | Criterio de usabilidad | **Resuelto el 21-dic:** `dn9zltt49os9` aceptada (coincide con PLAN_DE_PRUEBAS §6) |
| L4 | IDs relacionados con T2 | Mantener pendientes |
| L5 | Contenido del capítulo 8 | Después de L-OBJ y de resolver T3, T4 y T6 |
| L6 | Títulos y leyendas del capítulo 8 | Leyendas después de renumerar |
| L7 | Formato y paginación | Al final, sobre el documento ya aceptado |

**Verificación del Lote L0 ([V], API):** se compararon las lecturas de las 17:19 y de las 17:23.
- Se eliminaron los 75 párrafos del prompt: 4.213 caracteres, del índice 143374 al 147587.
- Los 638 elementos restantes del cuerpo son idénticos, sin contar la posición.
- Las notas al pie, las listas y los estilos son idénticos. En las imágenes solo cambiaron los enlaces temporales de descarga.
- Siguen intactos la Tabla 22, su fuente, la nota [PENDIENTE], los tres párrafos vacíos, el salto de página (`28zwgo2yd2gb`), el título BIBLIOGRAFÍA (`cmk7aswwd5s5`) y la primera referencia (AGUILAR y TILANO).
- Solo `wy83bfz31maf` cambió de estado (OPEN → ACCEPTED). Quedan 155 abiertas.

## I. Verificaciones pendientes

Están en la hoja **I_Verificaciones** (V1 a V8). Entre ellas:
- comprobar en una copia el orden dg54/eqpv;
- confirmar que queda una sola imagen en la Figura 3;
- revisar el estado del PR #32 al momento de aceptar;
- verificar que 8.2.2 no queda con un número huérfano;
- confirmar si BIBLIOGRAFÍA aparece en la tabla de contenido;
- encontrar la página de la cita de Bransford;
- aclarar la autoría de las sugerencias del capítulo 8: **resuelto el 20-dic**, ver la nota de corrección.

## J. Dictamen

Las 156 sugerencias están localizadas e inventariadas. Ninguna tiene un conflicto que impida resolverlas, siempre que se acepten por grupos y en orden.

- El único caso con riesgo de alterar el formato es dg54/eqpv, y tiene una secuencia segura.
- Una parte del trabajo no debe aceptarse todavía: los tres objetivos y las siete sugerencias que dependen de ellos, los seis IDs de T2, el capítulo 8 completo hasta que el equipo lo revise y el formato final.
- `wy83bfz31maf`, que no tenía dependencias, ya se aceptó y verificó (Lote L0, 20-dic).

No se ejecutará ninguna aceptación, rechazo ni modificación hasta recibir autorización expresa del usuario por lote.

## K. Intervención del 22 y 23 de diciembre (formato NTC 1486:2022)

Todos los cambios se hicieron **en modo sugerencia**. No se aceptó ni se rechazó ninguna sugerencia previa. Los objetivos, el PR #32 y el repositorio no se tocaron. El detalle está en la hoja **L_Formato_22_23dic**.

**Capítulo 8 (22-dic).** Se reestructuró en 39 sugerencias:
- títulos por nivel;
- retiro de los códigos internos D-xx;
- resumen de los 23 tipos en el cuerpo (Tabla 12) y fichas técnicas trasladadas a los Anexos A, B y C;
- estructura del numeral 8.3 con notas, sin cifras preliminares;
- títulos de nivel 3 y 4 en línea propia con mayúscula inicial.

**Leyendas (23-dic).** Se revisaron 80 leyendas de los capítulos 7, 8 y anexos (39 de tablas y 41 de figuras). Todas quedan en Arial 12, con negrita solo en el rótulo «Tabla N.» o «Figura N.». Verificado carácter por carácter por API.

**Líneas de fuente (23-dic).** Las líneas «Fuente: elaboración propia» quedan en Arial 12 sin negrita.

**Espaciado (23-dic).** 54 párrafos del cuerpo y de notas del capítulo 8, en 34 bloques, quedan con interlineado sencillo y 12 pt antes y después, igual que el capítulo 7. Verificado por API: todos los párrafos objetivo tienen la sugerencia, y no se creó ninguna inserción ni eliminación de texto.

**Incidentes corregidos.**
- *Texto escrito sobre la leyenda de la Tabla 2:* se rechazaron las dos tarjetas resultantes.
- *Valores «12» escritos en dos celdas de la Tabla 6:* se rechazaron y se restauró el texto.
- *Título del documento cambiado a «12» por un diálogo que no abrió:* se restauró el título original. El cuerpo no cambió (verificado por API).

**Sugerencias residuales inocuas:** `27j0prkemsz0` y `4iiv47k4s6xi` (formato sobre el salto o la imagen de la Figura 1) y `bj6q92z79ig1` (espaciado de 8.2.1, superada por la sugerencia 12/12).

**Pendiente de formato (requiere decisión o trabajo posterior):**
- numeral de capítulo «8» frente a «8.» (numeración global de la lista);
- repetición de la fila de encabezado y rótulo «(Continuación)» en tablas que pasan de página;
- alineación de tablas;
- renumeración global de tablas;
- Tabla 1 duplicada y figuras con número de campo (T2);
- sugerencia de cursiva de Daniel (`r3jd…`).
