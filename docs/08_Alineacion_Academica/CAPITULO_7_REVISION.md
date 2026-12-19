# Capítulo 7 (Metodología): revisión integral del 2026-12-18

Sesión académica de Emanuel. Este documento registra el diagnóstico, los
cambios propuestos para el capítulo 7, el texto resultante y lo que queda
pendiente. Fuente del encargo: solicitud de Emanuel del 2026-12-18 bajo el
protocolo de trabajo académico.

**Estado (2026-12-18, 21:40): lote A v2 aplicado como SUGERENCIAS en el
Google Doc** (Chrome de Emanuel, modo «Sugerencias»; la API en modo
sugerencia sigue rechazada). Las 78 intervenciones del plan de interfaz
(equivalentes a las 124 operaciones de `cap7_lote_a_v2_124.json`) quedaron
registradas y verificadas por API: el texto del capítulo 7, si se aceptan
todas, coincide con el esperado; el texto anterior al capítulo 7 y el del
capítulo 8 en adelante no cambió. Ninguna sugerencia fue aceptada. Del
lote B se aplicaron solo las notas al pie; quedan pendientes las imágenes
de las Figuras 1, 2 y 5, el cambio de estilo del cuerpo de 7.2 y las filas
nuevas de las Tablas 2 y 5 (detalle en `INVENTARIO_SUGERENCIAS_CAP7.md`,
apartado 8).

## 1. Fuentes revisadas

- Google Doc maestro (lectura completa: capítulos 1 a 8, notas al pie).
- Repositorio, rama `feat/criterios-tr-ntc4595` (`cfff4a8`): `HANDOFF.md`,
  `CURRENT_STATE.md`, `DECISIONS.md`, `CHANGELOG.md`,
  `DEVELOPMENT_HISTORY.md`, `PLAN_DE_PRUEBAS.md`, `EVIDENCE_MATRIX.md`,
  `CHAPTER_MAPPING.md`, `ACADEMIC_STANDARDS.md`,
  `PROTOCOLO_FORMATO_FINAL.md`, `DOCUMENTO_MAESTRO_GOOGLE_DOCS.md`,
  `BITACORA_SESION_ACADEMICA.md`.
- Historial de commits de `master` (fechas de la primera etapa y de la
  reanudación).
- Código: `Modelo/alcons2.py`, `Datos/salones.py`, `tests/` (8 pruebas
  ejecutadas con Python 3.13: OK).

## 2. Diagnóstico

### Lo que estaba bien y se conserva
- Tabla 1 (clasificación), Tabla 2 (operacionalización), Tabla 3 (IDEAL),
  Tabla 4 (fases) y Tabla 5 (plan de pruebas): estructura sólida.
- La distinción entre verificación y validación (6.1.6) y la exclusión
  explícita de la validación experimental.
- Las cinco fases numeradas 7.4.3.1 a 7.4.3.5 (NTC 1486, 4.º nivel).
- La numeración 7.1–7.4.3.5 y las Tablas 1–5: el capítulo 8 las cita
  (7.4.2, 7.4.3, 7.4.3.3, 7.4.3.4, Tabla 5), así que no se renumeraron.

### Problemas encontrados
| # | Tipo | Problema | Tratamiento |
|---|---|---|---|
| 1 | Normativo / formato | Los siete párrafos del cuerpo de 7.2 tenían estilo «Título 2»: entrarían a la tabla de contenido como subtítulos | Pasados a texto normal |
| 2 | Conceptual | «Marco metodológico integrado» presentaba el patrón MVC como un marco metodológico; MVC es una decisión de arquitectura de la fase de diseño | 7.4 retitulado «Diseño metodológico»: tres niveles (investigación, IDEAL, desarrollo incremental); MVC ubicado en la fase de diseño |
| 3 | Diseño metodológico | No se explicaba cómo se relacionan los niveles ni cómo cada objetivo específico se atiende en las fases | Párrafos nuevos en 7.4 y Figura 1 |
| 4 | Fidelidad | 7.2 decía que «se usó» una hoja de cálculo de referencia; no existe todavía (`PLAN_DE_PRUEBAS.md` §4) | Redactado como instrumento previsto |
| 5 | Fidelidad | Tabla 4 atribuía a la fase de diseño «diagramas UML en PlantUML»; las fuentes PlantUML se crearon en dic-2026 para el documento | Cambiado a «diagramas de arquitectura y de navegación» |
| 6 | Fidelidad | 7.4.2 ubicaba los criterios de referencia en la secuencia de la primera versión; se incorporaron en la etapa de ajustes (D-021, dic-2026) | Secuencia separada por etapas |
| 7 | Terminología | Sommerville llama «validación» a la evaluación de cada incremento; el documento reserva ese término para mediciones en sitio | Aclaración en 7.4.2 |
| 8 | Respaldo | «Descriptivo y evaluativo»: «evaluativo» no es un alcance de Hernández Sampieri; la clasificación por propósito (aplicada) no tenía fuente | Alcance «Descriptivo»; propósito sustentado en el Manual de Frascati |
| 9 | Respaldo | Citas sin página (notas 107 y 109) | Páginas verificadas: Hernández Sampieri p. 6, 92, 152-154; Sommerville p. 32-33 |
| 10 | Coherencia | Tabla 2 no tenía R ni Dc, aunque intervienen en el %ALCons; «Parámetro» no estaba definido | Filas y definición agregadas |
| 11 | Coherencia | Tabla 3 y 4 asignaban la fase de pruebas solo al OE3, aunque verifica los algoritmos (OE1) y evalúa la interfaz (OE2) | OE1, OE2 y OE3 |
| 12 | Evidencia | Pendiente de fechas: el repositorio ya registra la primera versión (20–25 abr 2025) y la reanudación (29 ago 2026) | Fechas incorporadas; queda pendiente solo la fecha de inicio |
| 13 | Evidencia | Tabla 5 no registraba las pruebas de regresión, que sí se hicieron (8.2.4.1); criterio de usabilidad vacío | Fila nueva; «Por definir antes de aplicar la prueba» |
| 14 | Figuras | Tres figuras marcadas «por elaborar» (marco, Gantt, flujo de verificación) | Figuras 1, 2 y 5 elaboradas (Gantt sustituido por línea de tiempo con hitos registrados) |
| 15 | Delimitación | 7.1 nombraba destinatarios distintos a los de la delimitación (2.2) | Alineado con 2.2 |

## 3. Figuras del capítulo (numeración final, tras trasladar al capítulo 8 las figuras marcadas)

| N.º | Título | Numeral | Fuente |
|---|---|---|---|
| 1 | Diseño metodológico del proyecto | 7.4 | `figuras/F-C7-01_diseno_metodologico.dot` (nueva) |
| 2 | Línea de tiempo del proyecto con los hitos registrados | 7.4.2 | `figuras/F-C7-02_linea_tiempo.dot` (nueva) |
| 3 | Tablero Kanban del desarrollo del software | 7.4.2 | Imagen existente |
| 4 | Diagrama de proceso general de la arquitectura MVC | 7.4.3.3 | Imagen existente |
| 5 | Procedimiento de verificación matemática de cada tipo de salón | 7.4.3.4 | `figuras/F-C7-05_flujo_verificacion.dot` (nueva; reemplaza «Flujo de actividades de prueba del software») |

Las figuras «Lógica interna del sistema», «Arquitectura de carpetas» y
«Diagrama de componentes – fase de implementación final» siguen en el
capítulo 7 con sus notas de traslado al capítulo 8; su traslado depende de
que se acepte el capítulo 8.

**Herramienta.** Las figuras nuevas se escribieron en Graphviz (DOT), no en
PlantUML: el entorno de la sesión no pudo instalar el renderizador de
PlantUML (Maven bloqueado por la red). DOT también es texto versionable y
reproducible; PlantUML usa Graphviz para dibujar. Exportar con
`dot -Tpng -Gdpi=200 archivo.dot -o archivo.png` y `dot -Tsvg ...`.

## 4. Referencias verificadas en esta revisión

- HERNÁNDEZ SAMPIERI, Fernández Collado y Baptista Lucio (2014, 6.ª ed.):
  enfoque cuantitativo y razonamiento deductivo, p. 6; alcance
  descriptivo, p. 92; investigación no experimental, p. 152; diseños
  transversales, p. 154. Consultado en los capítulos 1, 5 y 7 publicados
  por universidades (PUCE; estrategias-ic).
- OCDE. *Manual de Frascati 2015*, edición en español, FECYT, 2018:
  investigación aplicada (párr. 2.29) y desarrollo experimental
  (párr. 2.32), p. 54. DOI 10.1787/9789264310681-es (resuelve a la página
  oficial de la OCDE). Nota nueva en 7.1.
- SOMMERVILLE (2011, 9.ª ed.): desarrollo incremental, 2.1.2, p. 32-33.
- BRANSFORD y STEIN: la edición en español «Solución IDEAL de problemas» es
  de Editorial Labor, Barcelona (portada consultada). **La nota de la
  primera cita (6.1.7) dice «4 ed. 1993» sin ciudad ni editorial; no se
  pudo confirmar esa edición ni el año. Pendiente fuera del capítulo 7.**

## 5. Texto resultante del capítulo 7 (al aceptar las sugerencias)

Las tablas se resumen por sus cambios; el texto completo de cada celda
está en el Google Doc.

**7. METODOLOGÍA**

Este capítulo describe cómo se desarrolló el trabajo. Primero caracteriza
la investigación (7.1), establece la unidad de análisis y las fuentes de
datos (7.2) y operacionaliza las variables que el software recibe, calcula
y entrega (7.3). Después presenta el diseño metodológico (7.4), que articula
el método de solución de problemas IDEAL con un proceso de desarrollo
incremental organizado en cinco fases, y explica qué se hizo en cada fase,
con qué técnicas y con qué finalidad. Los productos de cada fase se
presentan en el capítulo 8.

**7.1 TIPO Y ENFOQUE DE LA INVESTIGACIÓN**

Una investigación puede clasificarse según varios criterios. Hernández
Sampieri, Fernández Collado y Baptista Lucio la caracterizan por su
enfoque, su alcance y su diseño, y asocian el enfoque cuantitativo con un
razonamiento deductivo[107]; el Manual de Frascati, por su parte, distingue
según su propósito la investigación básica, la aplicada y el desarrollo
experimental[nueva]. Este trabajo no corresponde a un solo tipo, sino que
combina varios, cada uno referido a un criterio distinto. La Tabla 1 resume
esa clasificación y la forma en que cada tipo se aplica en el proyecto.

Tabla 1 — cambios: Propósito («Se orienta a un objetivo práctico: …»);
Alcance «Descriptivo» («Especifica … sin buscar relaciones causales entre
variables»).

El carácter aplicado y tecnológico del trabajo implica que su producto
principal es una herramienta: un software de escritorio que integra los
modelos de cálculo, una interfaz gráfica y una fuente de datos, dirigido,
como se estableció en la delimitación del problema (2.2), a docentes,
estudiantes y responsables de la gestión de espacios sin formación en
acústica, y a técnicos que requieran una primera aproximación a las
condiciones de un aula. El enfoque cuantitativo y el diseño no experimental
determinan, a su vez, la forma de obtener los resultados: el software no
mide, sino que estima los parámetros acústicos con modelos de predicción a
partir de los datos registrados de cada aula.

**7.2 UNIDAD DE ANÁLISIS Y FUENTES DE DATOS** (cuerpo en texto normal)

La unidad de análisis es el tipo de salón. Las 63 aulas del Bloque H … (se
agrega «63»; resto igual). Las tres fuentes, sin cambios.

Los resultados del software dependen de la calidad de estas fuentes, porque
las reproduce tal como fueron registradas; su procedencia se examina con los
datos de partida, en 8.2.1.4.

Para obtener y procesar esta información se emplearon cinco técnicas: la
revisión documental, para seleccionar los modelos de cálculo y los criterios
de referencia; el análisis de datos secundarios, para estructurar el
levantamiento de las aulas y la tabla de coeficientes; la modelación
matemática, para expresar el cálculo como una secuencia de ecuaciones; el
desarrollo de software, para implementar esa secuencia, y las pruebas de
software, para comprobar su funcionamiento. Como instrumentos se usaron el
lenguaje Python con sus bibliotecas, Qt Designer, el sistema de control de
versiones Git con un repositorio en GitHub y un tablero Kanban para la
gestión de tareas. Para la verificación matemática se prevé, además, una
hoja de cálculo de referencia elaborada de forma independiente del código
(7.4.3.4).

**7.3 OPERACIONALIZACIÓN DE LAS VARIABLES**

La Tabla 2 presenta las variables del estudio, su papel en el cálculo y la
ecuación del marco teórico con que se obtienen. Las variables de entrada
describen el aula y provienen del levantamiento o del usuario; los
parámetros son valores fijos adoptados por el proyecto; las derivadas se
calculan a partir de las anteriores, y las de salida son los resultados que
el software entrega al usuario.

Tabla 2 — cambios: filas nuevas «Constante de la sala (R)» (ecuación 6) y
«Distancia crítica (Dc)» (ecuación 7); %ALCons con «Ecuaciones (8) y (9)»;
nivel de inteligibilidad con «Escala de 6.1.5, adaptada de Carrión».

Esta tabla enlaza el marco teórico con el software: cada variable de entrada
corresponde a un campo de los formularios o a un dato del levantamiento,
cada variable derivada a un paso del modelo de cálculo y cada variable de
salida a un elemento de la pantalla de resultados o del reporte en PDF. Esa
correspondencia es la que se comprueba en la verificación matemática
(7.4.3.4).

**7.4 DISEÑO METODOLÓGICO** (antes «Marco metodológico integrado»)

El diseño metodológico organiza el trabajo en tres niveles que responden a
preguntas distintas y se apoyan entre sí. El primero es el de la
investigación, descrito en los numerales 7.1 a 7.3, que define qué se
estudia, con qué datos y mediante qué variables. El segundo es el de la
solución del problema, guiado por el método IDEAL (7.4.1), que orienta el
trabajo desde la identificación del problema hasta la evaluación de lo
logrado. El tercero es el de la construcción del producto, a cargo de un
proceso de desarrollo incremental (7.4.2) organizado en cinco fases
(7.4.3), cuya ejecución se gestionó con un tablero Kanban y se controló con
el repositorio de código.

Los niveles se relacionan por concreción progresiva. El enfoque cuantitativo
y las variables de la Tabla 2 fijan los datos que el software debe recibir
y los resultados que debe producir; los pasos de IDEAL establecen la lógica
general de la solución, y cada paso se materializa en una o varias fases del
desarrollo, en las que se generan productos concretos: requisitos, diseño,
código, pruebas y documentación. El patrón Modelo-Vista-Controlador (6.1.7)
no constituye un nivel metodológico adicional, sino la decisión de
arquitectura que se adoptó en la fase de diseño para organizar el código. La
Figura 1 muestra esta articulación y los objetivos específicos a los que
contribuye cada fase.

Figura 1. Diseño metodológico del proyecto — Fuente: elaboración propia

Cada objetivo específico (OE) del capítulo 4 se atiende en fases
determinadas. El OE1, referido a los algoritmos de cálculo, se desarrolla en
la fase de análisis, donde se seleccionan y formulan los modelos, y en la de
implementación, donde se programan, y se comprueba en la fase de pruebas y
verificación. El OE2, referido a la interfaz de usuario, se concreta en las
fases de diseño e implementación, se evalúa con la prueba de usabilidad y se
complementa con el manual de usuario de la fase de documentación y entrega.
El OE3, referido al informe técnico sobre la usabilidad y la precisión del
software, corresponde a las fases de pruebas y verificación y de
documentación y entrega. El OE4, referido a la personalización del análisis,
se atiende en la fase de implementación, con los formularios que permiten
ajustar los parámetros del aula, la presentación conjunta de los resultados
de Sabine y Eyring y la generación de los reportes. Las Tablas 3 y 4
detallan estas correspondencias.

**7.4.1 MÉTODO IDEAL** — primer párrafo sin cambios; en el segundo, «con los
objetivos específicos» (la sigla OE ya se definió). Tabla 3 — cambios:
«Actuar» agrega los criterios de referencia; «Logros» en presente
descriptivo («Comprende la verificación matemática…») y OE1, OE2 y OE3.

El carácter cíclico del método se manifestó durante el proyecto. En la
etapa de ajustes, la revisión del código frente a las ecuaciones del marco
teórico y a los datos de partida, que corresponde al paso de logros,
identificó inconsistencias en el cálculo de la distancia crítica y en los
nombres de algunos materiales; esos hallazgos devolvieron el trabajo a los
pasos de definición y actuación, en los que se definieron las correcciones
descritas en 8.2.4.2.

**7.4.2 DESARROLLO INCREMENTAL Y TABLERO KANBAN**

El software se construyó de forma incremental: cada versión agregó funciones
a la anterior y se revisó antes de continuar. Este modo de trabajo intercala
la especificación, el desarrollo y la evaluación de cada versión, en lugar
de tratarlas como etapas separadas, y es la base de los métodos ágiles[109].
Sommerville denomina validación a esa evaluación; en este documento, sin
embargo, el término se reserva para la comparación con mediciones en sitio
(6.1.6), por lo que la evaluación de cada incremento se entiende como
revisión y prueba.

El trabajo se realizó en pareja, sin una división estricta de roles, con
revisiones periódicas del director del proyecto, y transcurrió en dos etapas
separadas por una pausa. En la primera se construyó la versión funcional del
software: primero el cálculo del tiempo de reverberación, luego la
inteligibilidad, la base de datos de los 23 tipos de salón y los reportes en
PDF. Esa etapa duró un periodo cercano a tres meses, y su resultado quedó
registrado en el repositorio entre el 20 y el 25 de abril de 2025. El
proyecto se retomó el 29 de agosto de 2026 en una etapa de ajustes y
mejoras, que corrigió defectos, reorganizó la interfaz y los reportes, e
incorporó los criterios de referencia del tiempo de reverberación y la
escala de valoración del %ALCons (8.2.3). La Figura 2 sitúa en el tiempo los
hitos registrados de ambas etapas.

Figura 2. Línea de tiempo del proyecto con los hitos registrados — Fuente:
elaboración propia, con base en el historial del repositorio del proyecto

Las tareas se gestionaron en un tablero Kanban con tres columnas, «Por
hacer», «En proceso» y «Completado» (Figura 3), que permitió ver en todo
momento qué estaba pendiente y qué se había terminado; durante la primera
etapa el tablero se usó de forma continua. El control de los cambios se
apoyó en Git: cada modificación quedó registrada en el historial del
repositorio y, en la etapa de ajustes, las decisiones técnicas que afectaban
el comportamiento del software se documentaron con un identificador, su
fundamento y su estado (8.2.3.2), de modo que cada cambio puede rastrearse
hasta su justificación.

[Pendiente: precisar la fecha de inicio de la primera etapa y si el tablero
Kanban se retomó en la etapa de ajustes. Las demás fechas se tomaron del
historial del repositorio.]

Figura 3. Tablero Kanban del desarrollo del software — Fuente: elaboración
propia

**7.4.3 FASES DEL DESARROLLO** — párrafo sin cambios. Tabla 4 — cambios:
Diseño («diagramas de arquitectura y de navegación»; «ventanas diseñadas en
Qt Designer»); Pruebas («Pruebas de regresión; …», «Comparación de
resultados entre versiones; …», OE1, OE2 y OE3). Se elimina el marcador del
diagrama de Gantt (lo sustituye la Figura 2).

**7.4.3.1 Fase de análisis** — se agrega al final: «Su propósito fue
traducir el problema en un conjunto delimitado de requisitos y en un modelo
de cálculo explícito, de modo que las fases siguientes partieran de una
especificación clara.»

**7.4.3.2 Fase de diseño** — sin cambios.

**7.4.3.3 Fase de implementación** — «Los módulos se programaron en el orden
descrito en 7.4.2: en la primera etapa, el cálculo del tiempo de
reverberación con Sabine y Eyring, la inteligibilidad con el %ALCons, la
base de datos de los 23 tipos de salón y los reportes en PDF; en la etapa de
ajustes, los criterios de referencia. […] La Figura 4 muestra el recorrido
de una evaluación entre las tres capas del software.»

**7.4.3.4 Fase de pruebas y verificación** — «La Tabla 5 describe las
pruebas, su procedimiento, su criterio de aceptación y su estado.» Tabla 5 —
cambios: fila nueva «Pruebas de regresión» (realizadas); pruebas unitarias
«existen ocho pruebas automatizadas de los criterios de referencia del TR,
que se ejecutan sin fallas»; usabilidad «Por definir antes de aplicar la
prueba». Después de la tabla: «… de acuerdo con el último paso del método
IDEAL. La Figura 5 resume el procedimiento de verificación que se aplica a
cada tipo de salón.»

Figura 5. Procedimiento de verificación matemática de cada tipo de salón —
Fuente: elaboración propia (reemplaza la figura anterior de tres imágenes).

**7.4.3.5 Fase de documentación y entrega** — sin cambios.

## 6. Pendientes y decisiones para el equipo

1. **Fecha de inicio de la primera etapa** y si el Kanban se retomó
   (nota en 7.4.2).
2. **Objetivos 3 y 4** (sugerencias abiertas desde el 2026-12-04). El
   capítulo se redactó con la parte común a ambas versiones («informe
   técnico sobre la usabilidad y la precisión»; «personalización del
   análisis»). Si se mantiene la redacción antigua del OE3 («validar
   mediante mediciones reales»), contradice 6.1.6 y 7.4.3.4, ya aceptados.
3. **Mención de la IA**: la etapa de ajustes se apoyó en asistentes de IA
   para revisar código y documentación. No se agregó ninguna frase, porque
   `DOCUMENTO_MAESTRO_GOOGLE_DOCS.md` la deja pendiente de confirmar con el
   director o la universidad.
4. **Títulos de 3.er nivel en mayúscula sostenida** (MÉTODO IDEAL, etc.): la
   NTC 1486 (4.2.2.2) pide mayúscula inicial y texto en el mismo renglón.
   Es una decisión para todo el documento en el paso a Word; no se cambió
   solo en este capítulo para no romper la consistencia.
5. **Leyendas de figura**: las de las Figuras 3 y 4 tenían campo de número
   vacío; se escribió el número a mano (como en el capítulo 8). En Word,
   todas las leyendas se reinsertan con numeración automática.
6. **Traslado de figuras al capítulo 8** (lógica interna, carpetas,
   componentes) y eliminación de la antigua tabla de requisitos: siguen
   condicionados a que se acepte el capítulo 8.
7. **Nota de Bransford y Stein** (6.1.7): completar ciudad y editorial
   (Barcelona: Labor) y confirmar edición y año.
8. **Sommerville en 6.1.7** usa «validación» en el sentido de ingeniería de
   software; conviene la misma aclaración que se hizo en 7.4.2 (fuera del
   alcance de esta intervención).
