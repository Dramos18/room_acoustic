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

## 6. Lote A v2 (2026-12-18, 17:30) — versión de aplicación

- Archivo: `herramientas/operaciones/cap7_lote_a_v2_124.json`, generado por
  `herramientas/edits_a2.py` (copia de `edits_a.py` con dos cambios) sobre
  la revisión `AIABs5-LrtllAPkdMVc80…OZs` del Google Doc.
- Cambio 1: párrafo de objetivos de 7.4 reescrito según el apartado 5:
  cita el texto aprobado del OE1 al OE4 y declara que el componente de
  validación con mediciones reales del OE3 no se atiende con esta
  metodología, y que el software calcula siempre con Sabine y Eyring y
  entrega resultados en PDF (OE4). Remite al capítulo 8 para el estado de
  cada objetivo.
- Cambio 2: el marcador en cursiva de la Figura 1 se reemplaza completo
  (no por palabras), para que no queden fragmentos en cursiva en el texto
  nuevo.
- Resultado: 124 operaciones. Los primeros 22 bloques son idénticos a v1.
  v1 (130) y la versión sin agrupar (326) se conservan sin cambios.

## 7. Acceso a Google Docs (2026-12-18, 17:30)

- La cuenta conectada **sí puede editar**: una prueba sin efecto en el
  contenido (crear y borrar un rango con nombre en la misma llamada) se
  aplicó; el cuerpo y las notas quedaron idénticos.
- La API rechaza **solo el modo sugerencia** (`writeMode: SUGGEST`):
  tres intentos, «Permission denied».
- Por autorización de Emanuel (17:35), las sugerencias se aplican desde su
  Chrome con el modo «Sugerir» de Google Docs. No se usa la API en modo
  directo.

## 8. Aplicación en el Google Doc (2026-12-18, 18:00–21:40)

Método: Chrome de Emanuel, modo «Sugerencias», búsqueda por anclas únicas
con verificaciones automáticas (modo activo, foco y una sola coincidencia)
antes de cada cambio; en celdas de tablas, selección con el ratón y
comprobación visual. Verificación por API después de cada grupo con
`verify.py` (simula las operaciones sobre la revisión base y compara el
texto aceptado).

Resultado verificado (lectura final por API):

- Lote A v2: 78 de 78 intervenciones del plan de interfaz aplicadas como
  sugerencias (equivalen a las 124 operaciones de la API). Capítulo 7 con
  todas aceptadas = texto esperado. Texto antes del capítulo 7 (incluidos
  los objetivos) y del capítulo 8 en adelante: idéntico a la revisión base.
- Sugerencias nuevas registradas: 77 identificadores (75 de texto, más la
  nota al pie nueva y cambios de formato). Sugerencias previas eliminadas:
  0 (las dos de Daniel sobre objetivos siguen intactas).
- Formato del texto nuevo (como sugerencias): sin cursiva en el texto que
  sustituye al marcador de la Figura 1; leyenda y fuente de la Figura 1 en
  negrita; párrafos nuevos en Arial 12, introducción justificada y sin
  numeración de lista.
- Lote B aplicado: nota al pie nueva del Manual de Frascati tras
  «desarrollo experimental» (7.1); «, p. 6, 92, 152-154.» en la nota de
  Hernández Sampieri (Op. cit.) y «, p. 32-33.» en la de Sommerville
  (Op. cit.).
- Errores propios corregidos durante la aplicación (sugerencias rechazadas
  por mí, sin tocar las de otros): un reemplazo desplazado en la nota
  pendiente de 7.4.2, una coma mal ubicada en la Tabla 3, un párrafo con
  «0» y numeración creado por un atajo, y una «f» escrita por el atajo de
  nota al pie (borrada).

Pendiente (no aplicado):

- Imágenes de las Figuras 1, 2 y 5: «Insertar imagen > Por URL» no acepta
  las URL de GitHub (Docs no puede descargarlas; probablemente porque el
  repositorio no es público). Los párrafos vacíos para cada imagen ya
  están. Alternativas a decidir por Emanuel: subirlas desde el ordenador o
  insertarlas él mismo.
- Estilo del cuerpo de 7.2 (de «Título 2» a texto normal), filas nuevas R
  y Dc en la Tabla 2 y fila de pruebas de regresión en la Tabla 5.
- Leyendas nuevas (Figuras 1, 2 y 5) en estilo «Normal» con negrita; las
  demás leyendas del documento usan el estilo «Título». Unificar en la
  pasada de formato.

## 9. Lote B en el Google Doc (2026-12-19, 10:20–11:00)

Autorización de Emanuel del 19-dic. Todo en modo «Sugerencias», desde
Chrome; ninguna sugerencia aceptada.

Aplicado y verificado por API:

- Figuras 1, 2 y 5 insertadas desde los PNG del repositorio
  (`figuras/F-C7-01`, `F-C7-02`, `F-C7-05`, commit `8dd0491`) con el
  selector de archivos de Docs (sin enlaces). Figuras 1 y 2 al ancho de la
  caja de texto (17,6 cm); Figura 5 al 65 % (11,4 × 12,8 cm) y centrada.
  Contenido revisado contra el capítulo: OE por fase iguales a las Tablas 3
  y 4; umbrales de la Figura 5 iguales a la Tabla 5; hitos de la Figura 2
  iguales al texto de 7.4.2.
- Cuerpo de 7.2 (siete párrafos, incluida la lista de fuentes): de
  «Título 2» a «Texto normal», con Arial 12, interlineado sencillo y
  12 pt antes y después (la lista, 0 pt), como el resto del cuerpo.
- Leyendas y fuentes de las Figuras 1, 2 y 5 con el estilo «Título»
  (Arial 10, negrita), igual que las demás leyendas; «Mantener con el
  siguiente» en las leyendas y en el párrafo de imagen de las Figuras 2 y 5
  para que leyenda, figura y fuente no se separen de página.
- Tabla 5: fila nueva «Pruebas de regresión», redactada según la evidencia
  del repositorio (no según la propuesta original):
  comparación con script de los 23 tipos de salón entre la versión anterior
  y la nueva (TR de Sabine y de Eyring y reporte de inteligibilidad),
  **no automatizada**; criterio: valores idénticos; estado: realizadas en
  los cambios de septiembre a diciembre de 2026 registrados en
  `CHANGELOG.md`; en la corrección del 13-sep-2026 solo se comparó el caso
  de referencia. Evidencia: CHANGELOG (2026-09-13, 09-14, 09-18, 10-11,
  12-04, 12-07); TESTING.md y CODEBASE_AUDIT.md (no hay suite automatizada
  de regresión); SOFTWARE_VALIDATION.md (la regresión demuestra estabilidad,
  no exactitud ni validación experimental).
- Resultado de la verificación: texto anterior al capítulo 7 y del capítulo
  8 en adelante idéntico; capítulo 7 = texto esperado del lote A más la
  fila nueva y las tres imágenes; 0 sugerencias eliminadas (49 previas y
  las del 18-dic intactas).

No aplicado — discrepancia (requiere decisión):

- Filas R y Dc de la Tabla 2. (1) La propuesta asignaba «Ecuación (6)» a R
  y «Ecuación (7)» a Dc, pero en el documento la (6) es Dc = 0,14·√(Q·R) y
  la (7) es R = S·ᾱ/(1 − ᾱ). (2) La definición propuesta de R («en
  2000 Hz») no corresponde al código: R usa el ᾱ fijo de
  `Datos/salones.py`, no una banda. (3) El software calcula hoy Dc con
  0,21·√(V/TR₂₀₀₀) (`Modelo/alcons2.py`, `generar_reporte`), no con la
  ecuación (6); la corrección está aprobada (D-022) pero sin implementar.

### 9.1 Fe de erratas (2026-12-19, 12:10)

El punto (1) de la discrepancia anterior es **incorrecto**: revisado el
documento visualmente, la ecuación (6) es R = S·ᾱ/(1 − ᾱ) y la (7) es
Dc = 0,14·√(Q·R). La numeración de la propuesta original (R → 6, Dc → 7)
era la correcta y coincide con el capítulo 8 (Tablas 18 y de correcciones:
«Calcular Dc con la ecuación (7)»). Los puntos (2) y (3) siguen vigentes, y
D-022 también cambia el origen de ᾱ (ᾱ = A/S en 2000 Hz). Las filas R y Dc
no se han aplicado; se espera la confirmación de la numeración.

Legibilidad de las figuras (cálculo con el tamaño de letra del .dot a
200 ppp y el ancho insertado): Figura 1 ≈ 4,3–5,0 pt; Figura 2 ≈ 5,7 pt;
Figura 5 (11,4 cm) ≈ 6,1–6,7 pt; con 15 cm, ≈ 8,0–8,8 pt. Las Figuras 1 y 2
no alcanzan un tamaño legible impreso sin rediseñar su disposición.

Nota al pie de Frascati: la NTC 1486:2022 (ejemplos de las secciones
19–20) y las 149 notas existentes del documento escriben el título sin
cursiva; se deja sin cursiva.

### 9.2 Ajustes autorizados el 2026-12-19 (19:47 y 19:58), aplicados como sugerencias

Todo se aplicó desde el navegador en modo «Sugerencias». No se aceptó ni eliminó ninguna sugerencia.

- **Tabla 2:** dos filas nuevas debajo de «Factor de directividad (Q)».
  - «Constante de la sala (R) | Derivada | Capacidad de absorción del aula, calculada con el área total de las superficies (S) y el coeficiente medio de absorción (ᾱ). El software toma ᾱ del valor fijo registrado para cada tipo de salón en la base de datos (Datos/salones.py) | m² | Ecuación (6)».
  - «Distancia crítica (Dc) | Derivada | Distancia a la que el nivel del sonido directo iguala al del campo reverberante; fija el cambio de tramo del %ALCons en 3,16·Dc | m | Ecuación (7), formulación aprobada en D-022 (ver nota)».
- **Nota bajo la Tabla 2** (antes de la fuente, Arial 10, sin negrita): «Nota: la tabla presenta la formulación de referencia del documento. El software vigente toma un coeficiente medio de absorción fijo por tipo de salón y calcula Dc como 0,21·√(V/TR₂₀₀₀). La decisión D-022 aprueba calcular Dc con la ecuación (7) y ᾱ como A/S en la banda de 2000 Hz; estos cambios aún no están implementados (8.2.4.2).»
  - Se contrastó con el código: `Modelo/alcons2.py` (`calcular_dc` = 0,21·√(V/TR2000); `calcular_distancia_critica` está comentada) y `Datos/salones.py` (`coeficiente_medio` fijo).
  - También se contrastó con `DECISIONS.md` D-022 y con el capítulo 8 (ecuaciones (6) y (7), 8.2.4.2).
  - D-022 no se implementó en el código.
- **Figura 5:** pasa de 11,4 × 12,8 cm a 15 × 16,8 cm, con la proporción bloqueada y centrada. La letra impresa estimada queda entre 8,0 y 8,8 pt.
- **Figuras 1 y 2:** se reemplazaron por versiones verticales, aprobadas por el usuario tras ver la vista previa.
  - Archivos: `figuras/F-C7-01v_diseno_metodologico.{dot,png,svg}` y `figuras/F-C7-02v_linea_tiempo.{dot,png,svg}`, renderizados con Graphviz a 200 dpi.
  - Figura 1: 16 × 17,8 cm, letra impresa de unos 8–9 pt (antes 4–5 pt).
  - Figura 2: 16 × 14,9 cm, letra de unos 9,5 pt (antes 5,7 pt).
  - Ambas están centradas, con la leyenda y la fuente en la misma página.
  - El contenido es idéntico: los mismos niveles, pasos, fases, OE, hitos y fechas, en orden cronológico.
  - Los originales `F-C7-01_*` y `F-C7-02_*` se conservan.
  - Las imágenes se sustituyeron con «Reemplazar imagen» dentro de su propia sugerencia de inserción del lote B (mismo autor, pendiente). Por eso la sustitución, el tamaño y el centrado quedan dentro de esa sugerencia y no generan un identificador nuevo; los ID de objeto `kix.oku2spxvcofl` y `kix.sah0awrnuoi3` se mantienen.
- **Verificación por API** (comparación con la lectura posterior al lote B):
  - Identificadores de sugerencia: 129 → 131. Los dos nuevos son `suggest.tp60i3m7ykbv` (filas de R y Dc) y `suggest.wz126zry24op` (nota). No se eliminó ninguno.
  - El texto antes del capítulo 7 y desde el capítulo 8 es idéntico, igual que las notas al pie.
  - En el capítulo 7 solo cambian las dos filas y la nota.

## 10. Ronda final de correcciones del capítulo 7 (2026-12-19, 20:51–22:00)

Autorizada por el usuario tras la auditoría académica. Todo se aplicó en Google Docs en modo «Sugerencias», desde el navegador. No se aceptó ninguna sugerencia.

### 10.1 Correcciones aplicadas

| Hallazgo | Ubicación | Cambio |
|---|---|---|
| C2 | 7.4.2, párrafo del tablero | Se describe el tablero real: GitHub Projects con cuatro columnas («TO DO», «En Proceso», «En Revisión», «Hecho»). Las tarjetas corresponden a incidencias creadas el 13-may-2025, después de la primera versión. Se retiran «ver en todo momento» y «se usó de forma continua». |
| C2 | 7.4, párrafo introductorio, y 7.2 | «cuya ejecución se gestionó con un tablero Kanban» pasa a «cuyas tareas se registraron en un tablero Kanban». «para la gestión de tareas» pasa a «para el registro de las tareas». |
| C3 | 7.4.1, último párrafo | «…devolvieron el trabajo al paso de definición, en el que se aprobaron las correcciones descritas en 8.2.4.2; su implementación, que corresponde al paso de actuación, está pendiente.» |
| C4 | Tabla 2, fila R, y nota | ᾱ: «usa el valor registrado para cada tipo de salón (Datos/salones.py) o el que ingresa el usuario en los módulos de tiempo de reverberación e inteligibilidad». Verificado: M3 usa `salones.py`; M1 usa `coeficienteMedio` (`ventTiempoReverberacion.py:409`); M2 usa el campo de `ventInteligibilidad.py`. |
| C5 | Nota al pie de Frascati y bibliografía | Paginación: «p. 53-54, párr. 2.24, 2.29 y 2.32», verificada en el texto de FECYT. Entrada bibliográfica nueva entre OMNI CALCULATOR y ÖZGÜVEN, con ISBN 978-92-64-31068-1 y el DOI de la página oficial de la OCDE. El lugar (Madrid) se deduce del depósito legal M-21470-2018, porque el colofón no indica ciudad. |
| I1 | Tabla 1 y párrafo siguiente | «Aplicada»; la descripción habla de «herramienta de evaluación acústica». Se retira «tecnológico». No se usa «desarrollo experimental». |
| I2 | Tablas 3 y 4 | Asterisco en el OE4 (Implementación, paso A) y en el OE3 (Pruebas y verificación, paso L, Documentación y entrega). Cada tabla lleva una nota antes de su fuente: «* El objetivo se atiende parcialmente: …(ver 7.4).» |
| I3 | 7.4.2 y Tabla 5 (pruebas unitarias) | Los criterios y las ocho pruebas están en la rama `feat/criterios-tr-ntc4595`; el PR #32 sigue abierto y su integración está pendiente. Las 8 pruebas pasan en esa rama (verificado el 19-dic). |
| I4/R7 | 7.4.2 | Se retira «en pareja, sin una división estricta de roles, con revisiones periódicas»; el texto dice ahora «los dos autores, con el acompañamiento del director». Se retiran «primero… luego» y «un periodo cercano a tres meses»; se agrega «la fecha de inicio de esa etapa no consta en el historial del repositorio». Se elimina el párrafo «[Pendiente: …]». 7.4.3.3: «en el orden descrito» pasa a «en las dos etapas descritas». |
| I5 | 7.4.3.2 | Se explica MVC+S con las capas reales Datos y Recursos, según `Datos/` y `Recursos/` y la Tabla 10 del capítulo 8. |
| T5 | Tabla 2, fila %ALCons | «calculado con el TR de Sabine en 2000 Hz o, en el módulo de inteligibilidad, con el TR que ingresa el usuario». El módulo activo es `Modelo/calculoRT2.py` (`sabine_rt[2000]`); `calculoRT.py` es la versión anterior y hace lo mismo. |
| R1 | Notas al pie | HERNÁNDEZ SAMPIERI, FERNÁNDEZ COLLADO y BAPTISTA LUCIO, Op. cit., p. 6, 92, 152-154 · BRANSFORD y STEIN, Op. cit. · SOMMERVILLE, Op. cit., p. 32-33 · OBERKAMPF y TRUCANO, Op. cit., p. 14 |
| R2 | Notas al pie | Oberkampf p. 14 (definiciones AIAA, §2.1, verificada en el informe SAND2002-0529). Hunt p. 27 (principio DRY, 1.ª ed. 1999; dos fuentes coinciden). Bransford: **página sin verificar**; la nota queda sin página. |
| R3 | Tabla 2 | La llamada «*» va en las ecuaciones (6) y (7); la nota empieza con «*». |
| R5 | 7.4.1, 7.4.2, 7.4.3 | Títulos en mayúscula inicial: «Método IDEAL», «Desarrollo incremental y tablero Kanban», «Fases del desarrollo». |
| R6 | 7.4.3 y 7.4.3.5 | Se elimina «Los resultados de cada fase se presentan en el capítulo 8» de 7.4.3 y se conserva en la introducción. 7.4.3.5 se reescribe con su propósito, en lugar de repetir la Tabla 4. |
| Redacción | 7.1 | «su producto principal es una herramienta: un software» pasa a «es un software». |

### 10.2 No aplicado, con su motivo

- **T1 (`dg54o78q8pec`):** no se rechazó. Esa sugerencia incluye, además del cambio a Título 2, la inserción del texto de dos párrafos de 7.2 («Los resultados del software dependen…» y «Para obtener y procesar…») y la eliminación de «Las técnicas empleadas fueron». Rechazarla quitaría ese texto. Al aceptar hay que hacerlo en orden: primero `dg54o78q8pec` y después `eqpv0or2m3qp` (Texto normal), o volver a aplicar «Texto normal» a ese párrafo.
- **R4 (tablas partidas):**
  - «Fijar filas de encabezado» es una propiedad de tabla y no queda registrada como sugerencia; aplicarla sería un cambio directo.
  - La paginación cambiará al aceptar las sugerencias, porque desaparece el texto tachado.
  - Por eso «(Continuación)» y la repetición de encabezados de las Tablas 2, 4 y 5 se aplicarán sobre el documento ya aceptado.
- **Figura 3:** se preparó una versión sin la marca de agua (`figuras/F-C7-03_kanban_limpia.png`). Los píxeles modificados están solo en la franja (1015,376)–(1294,422); el resto de la imagen es idéntico. El original se conserva en `figuras/F-C7-03_kanban_original.png`, extraído de `Academico/proyectoGradoSoftware.docx`. Aprobada y sustituida el 2026-12-20 (ver §10.6).
- **Conteo de tarjetas:** el usuario indicó 30 tarjetas. El repositorio tiene 30 incidencias creadas el 13-may-2025, pero los contadores de la captura suman 27 (3 + 3 + 5 + 16). Por eso el texto no da una cifra.

### 10.3 Limpieza de errores propios

- Al escribir «* » al inicio de un párrafo, Docs lo convirtió en lista automática (dos veces). Se deshizo con Ctrl+Z, o con el botón de lista. Quedó una sugerencia mía de formato de lista sobre la fuente de la Tabla 4; se rechazó, porque la había creado yo en esta ronda. No es una sugerencia anterior.
- Un asterisco quedó en una posición equivocada en la Tabla 3 y se borró.
- Hubo un doble espacio en la nota de la Tabla 3 y se corrigió.
- La primera inserción de la entrada bibliográfica heredó el enlace de OMNI. Se deshizo por completo y se volvió a insertar al comienzo de la entrada de ÖZGÜVEN.
- La primera inserción del párrafo del tablero quedó dentro de la eliminación `ug88ueu5x3vn`. Se deshizo y se rehízo a mitad de la oración.

### 10.4 Verificación por API (lectura final)

- Identificadores de sugerencia: 131 → 155. Hay 24 nuevos y no se eliminó ninguno anterior. Docs fusiona a veces una inserción nueva con la sugerencia contigua del mismo autor (por ejemplo, `26ux2qsog9w5`), pero los identificadores anteriores siguen presentes.
- El texto anterior al capítulo 7, incluidas sus notas, es idéntico. También lo es el texto del capítulo 8 hasta antes de la bibliografía.
- La bibliografía solo cambia por la entrada de la OCDE.
- Objetivos (capítulo 4): elementos idénticos, incluidas las tres sugerencias pendientes del 4-dic (`1no60p3eypu7`, `tibxa4r5q532`, `2r3conjimj7g`).

### 10.5 Incidencias para la siguiente intervención (capítulo 8 y código; sin cambios ahora)

- **T2:** en el capítulo 7 quedan, sin sugerencia de borrado, la segunda «Tabla 1» (requisitos), tres títulos «Figura .» con campo de numeración (lógica interna, carpetas y componentes) y tres notas de edición. Se resolverán cuando se acepte el capítulo 8.
- **T3:** el capítulo 7 termina en la Figura 5 y el capítulo 8 empieza en la Figura 7. Las notas de edición del capítulo 8 usan la numeración antigua («Figura 2 trasladada», «Figuras 3 y 6»).
- **T4:** la nota de edición del capítulo 7 dice «8.2.2, Arquitectura del sistema»; debería decir 8.2.2.1. El título vacío de 8.2.2 tiene una sugerencia de pasar a texto normal (`f5oj94736sa`); después de aceptarla hay que comprobar que no quede numerado.
- **T6 (POR VALIDAR):** `Datos/salones.py` contiene diccionarios de ejemplo con valores anómalos (`coeficiente_medio` 10,0; `distancia` 12,0; dimensiones 12 × 121 × 22 m; `inteligibilidad: None`). Los valores de `coeficiente_medio` en los registros son 0,20 (1), 0,22 (4), 0,24 (6) y 0,25 (15). El capítulo 8 (Tabla 21) habla de un valor fijo «0,24»; no debe generalizarse.
- **Figura 1:** el diagrama no marca con asterisco el OE3 ni el OE4; habría que alinearlo con las Tablas 3 y 4 si se desea.
- **Bransford:** página de la edición en español (Labor) sin verificar; la primera cita, en el capítulo 6, no tiene ciudad ni editorial.

### 10.6 Sustitución de la Figura 3 (2026-12-20, autorizada por el usuario)

- Hecha en modo «Sugerencias» con una sola sugerencia, `suggest.hwob189i52uu` («Eliminar imagen» / «Añadir imagen»). La imagen anterior (`i.0`) queda marcada para eliminar y la nueva (`kix.2c5gb0a3go8o`) para insertar, en el mismo párrafo.
- No se usó «Reemplazar imagen», porque la imagen original es texto base y esa acción no garantiza que el cambio quede como sugerencia.
- Tamaño: el original medía 498,6 × 174,55 pt (17,59 × 6,16 cm); la nueva mide 498,6 × 175 pt. La diferencia de 0,45 pt de alto se debe al redondeo de la proporción de los píxeles (1294 × 453 en ambas). Sin recorte. La alineación del párrafo no cambió (izquierda, como el original).
- Contenido: la comparación píxel a píxel con el original muestra cambios solo dentro de la franja (1015,376)–(1294,422), donde estaba la marca «Activar Windows / Ve a Configuración para activar Windows». Las columnas, contadores y tarjetas son idénticos.
- El título «Figura 3. Tablero Kanban del desarrollo del software» y la fuente no cambiaron. El texto aceptado del documento es idéntico antes y después de la sustitución.
- Sugerencias: 155 → 156, sin eliminar ninguna anterior. Los capítulos protegidos y la bibliografía no cambiaron respecto de §10.4.
- En el repositorio se conservan el original y la versión limpia.
- No se hicieron ajustes de paginación (Tablas 2, 4 y 5) ni cambios en el capítulo 8.
