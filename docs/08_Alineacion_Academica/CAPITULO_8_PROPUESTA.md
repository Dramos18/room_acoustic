# Capítulo 8 — Resultados y desarrollo: propuesta de redacción

**Estado:** propuesta de la sesión académica (Emanuel), 2026-12-14. Se inserta
en el Google Doc como **sugerencias** para que los autores las acepten o
rechacen. Este archivo es la copia de trabajo y la referencia de trazabilidad;
el texto vigente es el del Google Doc.

**Criterios aplicados**

- Estructura alineada con las fases de 7.4.3 (7.4.3.1 a 7.4.3.5), con los
  mismos nombres: análisis; diseño; implementación; pruebas y verificación;
  documentación y entrega.
- No se repiten definiciones del capítulo 6 ni del 7: se remite al numeral
  (MVC → 6.1.7; verificación y validación → 6.1.6; criterios → 6.1.4;
  %ALCons y escala → 6.1.5; ecuaciones (1) a (9); plan de pruebas → Tabla 5).
- Estados de evidencia de `EVIDENCE_MATRIX.md`: implementado, probado,
  verificado matemáticamente, validado experimentalmente. Ningún resultado de
  este capítulo es "validado experimentalmente".
- No se borra ninguna figura. Las figuras que no corresponden quedan con una
  nota de edición y una propuesta en `FIGURAS_Y_TABLAS_PENDIENTES.md`.
- Numeración de tablas provisional (continúa la del capítulo 7: Tablas 1 a 5);
  se renumera al final en Word.
- `[PENDIENTE: …]` y `[Nota de edición: …]` se escriben en cursiva en el
  documento y se resuelven antes de la entrega.

**Fuentes de cada afirmación** (repositorio, rama `feat/criterios-tr-ntc4595`,
commit 679d181): `REQUIREMENTS.md`, `MODULES_SPECIFICATION.md`,
`UI_INVENTORY.md`, `ARCHITECTURE.md`, `REPORTS.md`, `DECISIONS.md`,
`CHANGELOG.md`, `DEVELOPMENT_HISTORY.md`, `TESTING.md`, `PLAN_DE_PRUEBAS.md`,
`HANDOFF.md` y el código (`Modelo/`, `Vista/`, `Controlador/`, `Datos/`).
Los números de 8.2.1.4 y 8.2.4.2 se recalcularon con el código el 2026-12-14
(ver bitácora).

---

## 8 RESULTADOS Y DESARROLLO

### 8.1 INTRODUCCIÓN AL CAPÍTULO

Este capítulo presenta los resultados del desarrollo del software en el orden
de las cinco fases descritas en el numeral 7.4.3: análisis, diseño,
implementación, pruebas y verificación, y documentación y entrega. Para cada
fase se exponen sus productos con la evidencia que los respalda: tablas,
diagramas, capturas de pantalla y reportes generados por el programa. Los
fundamentos teóricos y metodológicos no se repiten; cuando un resultado
depende de ellos, se remite al numeral correspondiente de los capítulos 6 y 7.

El estado de cada resultado se expresa con cuatro términos que no son
sinónimos. Un componente está implementado cuando existe y funciona en el
software; probado, cuando se ejecutaron pruebas que comprueban su
comportamiento; verificado matemáticamente, cuando sus resultados coinciden con
cálculos de referencia hechos de forma independiente, y validado
experimentalmente, cuando coinciden con mediciones en sitio. Como se explicó en
6.1.6, la validación experimental está fuera del alcance de este trabajo, de
modo que ningún resultado del capítulo tiene ese estado.

El capítulo termina con la aplicación del software a los 23 tipos de salón del
Bloque H (8.3) y con una síntesis de los resultados frente a los objetivos
específicos (8.4).

### 8.2 RESULTADOS POR FASE DE DESARROLLO

La Tabla 6 resume el resultado principal de cada fase, el numeral en que se
presenta y su estado.

**Tabla 6. Resultados por fase de desarrollo**

| Fase | Resultado principal | Numeral | Estado |
|---|---|---|---|
| Análisis | Requisitos funcionales y no funcionales; modelo de cálculo; datos de partida | 8.2.1 | Completada |
| Diseño | Arquitectura; interfaz gráfica; flujo de navegación; fichas técnicas; estructura de los datos | 8.2.2 | Completada; capturas por actualizar |
| Implementación | Software con tres módulos de cálculo, criterios de referencia, reportes en PDF y ayuda | 8.2.3 | Implementado; correcciones aprobadas por aplicar |
| Pruebas y verificación | Pruebas de regresión; pruebas automatizadas de los criterios; inconsistencias detectadas | 8.2.4 | En curso; verificación matemática y usabilidad por realizar |
| Documentación y entrega | Manual de usuario en la ayuda; repositorio; documento de grado | 8.2.5 | En curso |

Fuente: elaboración propia

#### 8.2.1 FASE DE ANÁLISIS

La fase de análisis (7.4.3.1) produjo tres resultados: los requisitos del
software, el modelo de cálculo que debía implementarse y los datos de partida.
La revisión de antecedentes y del marco referencial en que se apoya ya se
presentó en los capítulos 5 y 6.

##### 8.2.1.1 Requisitos funcionales

Los requisitos funcionales describen lo que el software debe hacer. La Tabla 7
los presenta con sus entradas, sus salidas y el módulo que los atiende; en ella
M1 corresponde al módulo de tiempo de reverberación, M2 al de inteligibilidad
del habla y M3 al de base de datos del Bloque H.

**Tabla 7. Requisitos funcionales**

| ID | Requisito | Entradas | Salidas | Módulo |
|---|---|---|---|---|
| RF-01 | Seleccionar el análisis que se desea realizar | Elección del usuario | Ventana del módulo elegido | Inicio |
| RF-02 | Registrar la geometría del aula | Largo, ancho y altura (m) | Volumen y área de las seis superficies | M1 |
| RF-03 | Asignar el material de cada superficie | Material del piso, el techo y las cuatro paredes | Coeficientes de absorción de 125 a 4000 Hz | M1 |
| RF-04 | Registrar los objetos adheridos a una superficie | Nombre, material y área de puertas, ventanas o tableros | Área descontada de la superficie y absorción propia del objeto | M1 |
| RF-05 | Registrar los objetos adicionales del aula | Nombre, material y cantidad de sillas, mesas u otros | Absorción por unidad sumada al total | M1 |
| RF-06 | Calcular el tiempo de reverberación | Datos de RF-02 a RF-05 | TR por banda con Sabine y Eyring, Tr MID y gráfica comparativa | M1 y M3 |
| RF-07 | Comparar el Tr MID con los criterios de referencia | Tr MID y volumen | Dentro o fuera del criterio NTC 4595:2025 y BB93 | M1 y M3 |
| RF-08 | Estimar la inteligibilidad del habla | Distancia, TR en 2000 Hz, volumen, superficie total y coeficiente medio de absorción | %ALCons, nivel de inteligibilidad, distancia crítica y constante de la sala | M2; opcional en M1 |
| RF-09 | Consultar y analizar un tipo de salón del Bloque H | Tipo de salón | Datos del aula y su análisis acústico | M3 |
| RF-10 | Generar el reporte técnico | Resultados del análisis | Archivo PDF | M1, M2 y M3 |
| RF-11 | Consultar la ayuda | Tema elegido | Guía de uso del software | Ayuda |

Fuente: elaboración propia

##### 8.2.1.2 Requisitos no funcionales

Los requisitos no funcionales fijan condiciones sobre la forma en que el
software presta sus servicios (6.1.7). La Tabla 8 los relaciona con la manera
de comprobar cada uno, de acuerdo con el plan de pruebas de la Tabla 5.

**Tabla 8. Requisitos no funcionales**

| ID | Atributo | Requisito | Comprobación |
|---|---|---|---|
| RNF-01 | Usabilidad | Una persona sin formación en acústica puede completar una evaluación guiada por la interfaz y la ayuda | Prueba de usabilidad |
| RNF-02 | Prevención de errores | Los datos se validan en el formulario y el error se señala junto al campo, sin ventanas que interrumpan el trabajo | Revisión de validaciones y pruebas |
| RNF-03 | Claridad del resultado | El veredicto se comunica con color, ícono y texto a la vez, nunca solo con color | Inspección de pantallas y reportes |
| RNF-04 | Adaptación a la pantalla | La interfaz se puede usar en resoluciones de 500 × 400 a 1920 × 1080 píxeles | Capturas en varias resoluciones |
| RNF-05 | Exactitud | Los resultados coinciden con cálculos de referencia dentro de 0,01 s en el TR y 0,1 puntos en el %ALCons | Verificación matemática |
| RNF-06 | Estabilidad de los resultados | Los cambios de interfaz o de presentación no alteran los valores calculados | Prueba de regresión con los 23 tipos de salón |
| RNF-07 | Mantenibilidad | Cálculos, ventanas y datos están separados, y los estilos se definen una sola vez | Revisión del código |
| RNF-08 | Portabilidad | El software se instala con dependencias fijadas en Windows y en Linux | Instalación comprobada en Linux; Windows por comprobar |
| RNF-09 | Consistencia de los reportes | Todos los PDF comparten encabezado, pie, tablas y escala de %ALCons | Inspección de reportes |
| RNF-10 | Licencias | Solo se usan bibliotecas de código abierto (6.3.3) | Revisión de dependencias |

Fuente: elaboración propia

##### 8.2.1.3 Modelo de cálculo

El modelo de cálculo es el del capítulo 6: Sabine y Eyring para el tiempo de
reverberación, el promedio de frecuencias medias para compararlo con los
criterios de referencia y el modelo de Peutz para el %ALCons. La Tabla 9
relaciona cada magnitud con su ecuación y con la función del software que la
calcula, lo que permite rastrear cualquier resultado desde la teoría hasta el
código.

**Tabla 9. Correspondencia entre el modelo de cálculo y el software**

| Magnitud | Ecuación o numeral | Función del software |
|---|---|---|
| Área de absorción equivalente (A) | Ecuación (1) | `calcular_absorcion` |
| Coeficiente medio de absorción (ᾱ) | Ecuación (2) | `calcular_rt60_eyring` |
| TR según Sabine | Ecuación (3) | `calcular_rt60_sabine` |
| TR según Eyring | Ecuación (4) | `calcular_rt60_eyring` |
| Tr MID | Ecuación (5) | `tr_mid` |
| Comparación con los criterios | Numeral 6.1.4 | `evaluar_criterios` |
| Constante de la sala (R) | Ecuación (6) | `calcular_constante_recinto` |
| Distancia crítica (Dc) | Ecuación (7) | `calcular_distancia_critica` |
| %ALCons | Ecuaciones (8) y (9) | `calcular_alcons` |
| Nivel de inteligibilidad | Numeral 6.1.5 | `evaluar_alcons` |

Fuente: elaboración propia

*[Nota de edición: aquí se ubica la Figura 2 trasladada del capítulo 7 (lógica
interna del sistema). Propuesta F-02: actualizarla como diagrama de
actividades del cálculo, en PlantUML.]*

*[Nota de edición: la distancia crítica aparece aquí con la ecuación (7), que
es la que adopta el documento. Mientras no se aplique la corrección D-022, el
software usa otra expresión; ver 8.2.4.2.]*

##### 8.2.1.4 Datos de partida

Los datos de partida son los 23 tipos de salón en que Rodríguez Barraza y
Jimeno Martínez agruparon las 63 aulas del Bloque H (capítulo 5), con sus
dimensiones, materiales, objetos adheridos y mobiliario. Sus volúmenes van de
89,1 m³ a 219,1 m³, de modo que todos quedan en el primer rango de la NTC
4595:2025, el de las aulas de hasta 283 m³ (6.1.4). Los coeficientes de
absorción provienen de una tabla de 39 materiales con valores en las seis
bandas de octava, que se almacena en la fuente de datos en hoja de cálculo.

*[PENDIENTE: identificar la fuente publicada de los coeficientes de absorción
y citarla con nota al pie; la tabla actual es una compilación secundaria
(HANDOFF 2026-12-07, punto 5).]*

#### 8.2.2 FASE DE DISEÑO

La fase de diseño (7.4.3.2) definió cómo se organiza el software para cumplir
los requisitos de 8.2.1. Sus resultados son la arquitectura, la interfaz
gráfica, el flujo de navegación, las fichas técnicas de los módulos y la
estructura de los datos.

##### 8.2.2.1 Arquitectura del sistema

El software aplica el patrón Modelo-Vista-Controlador descrito en 6.1.7,
complementado con dos capas de apoyo: Datos, que reúne las fuentes de
información y la generación de reportes, y Recursos, que reúne los elementos
gráficos y los estilos. En este documento esa organización se denomina MVC+S.
La Tabla 10 muestra qué contiene cada capa en el código y cuál es su
responsabilidad.

**Tabla 10. Capas de la arquitectura del software**

| Capa | Carpeta | Componentes principales | Responsabilidad |
|---|---|---|---|
| Modelo | `Modelo/` | `calculoRT2.py`, `alcons2.py`, `criteriosRT.py` | Calcular el TR, el %ALCons y la comparación con los criterios de referencia |
| Vista | `Vista/` | Diseños de Qt Designer (`.ui`), clases generadas a partir de ellos y ventanas de cada módulo y de la ayuda | Presentar formularios y resultados, validar entradas y navegar entre pantallas |
| Controlador | `Controlador/` | `controlTR.py`, `Controlador.py` | Enviar al modelo los datos del formulario o del salón elegido, y entregar a la vista los materiales y sus coeficientes |
| Datos | `Datos/` | `salones.py`, `coefs_absorcion.xlsx`, `utils/reportePDF.py` | Almacenar los 23 tipos de salón y los coeficientes, y generar los reportes en PDF |
| Recursos | `Recursos/` | Íconos, animaciones GIF y estilos (paleta de colores y tipografía) | Proveer los elementos gráficos y los estilos compartidos |

Fuente: elaboración propia

De esta organización se derivan dos decisiones de diseño. La primera es que
los tres módulos no tienen motores de cálculo independientes: la base de datos
del Bloque H usa el mismo cálculo y la misma pantalla de resultados del módulo
de tiempo de reverberación, de modo que un salón registrado y un aula ingresada
por el usuario se evalúan exactamente igual. La segunda es que los colores, la
tipografía y los componentes visuales se definen una sola vez en la capa de
recursos, en aplicación del principio DRY (7.4.3.2), y todas las ventanas los
reutilizan.

*[Nota de edición: la Figura 7 debe actualizarse para incluir `criteriosRT.py`
y la ventana de ayuda (propuesta F-07). Aquí se ubican también las Figuras 3 y
6 trasladadas del capítulo 7; evaluar si basta una sola figura de
arquitectura.]*

(Figura 7 existente: se conserva.)

##### 8.2.2.2 Diseño de la interfaz gráfica

Las ventanas se diseñaron en Qt Designer y se ajustaron por código cuando el
cambio no justificaba regenerarlas. Todas siguen el patrón visual del
formulario de tiempo de reverberación: una barra superior con el título y el
botón para regresar, el contenido en tarjetas sobre un fondo azul y una barra
inferior con la acción principal. La Tabla 11 presenta las pantallas del
software y la figura que muestra cada una.

**Tabla 11. Pantallas del software**

| Pantalla | Función | Figura |
|---|---|---|
| Inicio | Bienvenida y acceso a Iniciar y a Ayuda | Figura 8 |
| Iniciar análisis | Elegir uno de los tres módulos | Figura 9 |
| Formulario de tiempo de reverberación (M1) | Ingresar dimensiones, material de cada superficie, objetos adheridos y adicionales y, si se desea, los datos de inteligibilidad | Figura 10 |
| Base de datos del Bloque H (M3) | Elegir el tipo de salón y revisar sus dimensiones, superficies y objetos | Figura 11 |
| Resultados de tiempo de reverberación (M1 y M3) | Veredicto frente a los criterios, Tr MID, tabla por banda, gráfica de Sabine y Eyring e inteligibilidad, si se calculó | Figura 12 |
| Inteligibilidad del habla (M2) | Formulario de cinco datos y pantalla de resultados con el %ALCons, su nivel y la escala de valoración | Por agregar |
| Ayuda | Menú de seis temas con la guía de uso | Por agregar |

Fuente: elaboración propia

Tres criterios guiaron el diseño de estas pantallas. Primero, los errores de
ingreso se señalan junto al campo, que se resalta, con un mensaje breve y sin
ventanas emergentes que interrumpan el trabajo. Segundo, el resultado principal
se comunica con color, ícono y texto a la vez, para que no dependa solo del
color. Tercero, la interfaz se adapta al tamaño de la ventana: por debajo de
1100 píxeles de ancho, la gráfica y el panel de resultados se apilan en lugar
de mostrarse lado a lado.

*[Nota de edición: las capturas de las Figuras 8 a 12 corresponden a una
versión anterior del software y se reemplazan cuando la interfaz quede
congelada para la entrega. Faltan capturas del módulo de inteligibilidad
(formulario y resultados), de la ayuda y de una página del reporte PDF
(propuestas F-14 a F-17).]*

(Figuras 8 a 12 existentes: se conservan.)

##### 8.2.2.3 Flujo de navegación del sistema

La navegación es jerárquica y parte de la pantalla de inicio (Figura 13). La
opción Iniciar lleva a la pantalla de selección de análisis y la opción Ayuda
abre la guía de uso. Cada pantalla tiene un botón para regresar a la anterior
y otro para volver al inicio, de modo que el usuario siempre tiene una salida.
Desde la selección de análisis se recorre una de tres rutas:

- **Tiempo de reverberación.** El usuario ingresa las dimensiones, el material
  de cada superficie y, si existen, los objetos adheridos y adicionales; puede
  activar además la inteligibilidad, para lo cual ingresa la distancia entre
  hablante y oyente y el coeficiente medio de absorción. Al presionar Iniciar
  análisis, el software valida los datos, calcula y abre la pantalla de
  resultados, desde la cual se guarda el reporte en PDF.
- **Inteligibilidad del habla.** El usuario ingresa cinco datos —distancia
  entre hablante y oyente, TR en 2000 Hz, volumen, superficie total y
  coeficiente medio de absorción— y obtiene el %ALCons y su nivel en una
  pantalla de resultados propia, desde la que también genera el reporte.
- **Base de datos del Bloque H.** El usuario elige uno de los 23 tipos de
  salón, revisa sus datos y, al iniciar el análisis, llega a la misma pantalla
  de resultados de la primera ruta.

La ayuda presenta seis temas: cómo empezar, los tres módulos, los resultados y
el reporte en PDF, y la información del proyecto. Cada módulo se explica con
el mismo esquema de entrada, procesamiento y resultado.

*[Nota de edición: propuesta F-13: actualizar la Figura 13 como diagrama de
estados en PlantUML con todas las pantallas, las transiciones Atrás e Ir al
inicio y la ayuda; fuente en el repositorio.]*

(Figura 13 existente: se conserva.)

##### 8.2.2.4 Fichas técnicas de los módulos

Cada componente funcional del software se documentó en una ficha técnica con
la misma estructura: identificación, propósito, entradas, proceso, salidas,
validaciones, criterio de aceptación y estado. Las fichas remiten a las
ecuaciones del capítulo 6 en lugar de repetirlas, y sus criterios de
aceptación son los del plan de pruebas de la Tabla 5. Las Tablas 12 a 17
corresponden a los módulos de tiempo de reverberación, inteligibilidad del
habla y base de datos, y a los componentes de criterios de referencia, reporte
en PDF y ayuda.

Formato propuesto para las seis fichas: tabla de dos columnas; primera fila
combinada con el nombre del módulo y fondo gris claro; primera columna en
negrita; sin colores, para que la impresión en blanco y negro conserve la
lectura (NTC 1486, tablas).

**Tabla 12. Ficha técnica del módulo de tiempo de reverberación (M1)**

| Elemento | Descripción |
|---|---|
| Archivos | `Modelo/calculoRT2.py` (cálculo); `Vista/ventTiempoReverberacion.py` (formulario); `Vista/ventGraficaRT.py` (resultados); `Controlador/controlTR.py` |
| Requisitos | RF-02 a RF-07 y RF-10 |
| Propósito | Estimar el TR por banda de octava con Sabine y Eyring, y el Tr MID, a partir de la geometría, los materiales y los objetos del aula |
| Entradas | Largo, ancho y altura (m); material de cada una de las seis superficies; objetos adheridos (nombre, material y área); objetos adicionales (nombre, material y cantidad); de forma opcional, la distancia y el coeficiente medio para la inteligibilidad |
| Proceso | Calcula el área de las seis superficies; descuenta los objetos adheridos y los suma con su propio coeficiente; obtiene A por banda (ecuación 1) y el TR con las ecuaciones (3) y (4); promedia 500, 1000 y 2000 Hz para el Tr MID (ecuación 5) y lo compara con los criterios (Tabla 15) |
| Salidas | TR de Sabine y de Eyring por banda; Tr MID; veredicto frente a los criterios; gráfica comparativa; reporte en PDF de tres páginas, o de cuatro si incluye inteligibilidad |
| Validaciones | Dimensiones numéricas mayores que 1 m; material válido en cada superficie; suma de los objetos adheridos no mayor que el área de su superficie; campos obligatorios completos; si la absorción no permite un valor finito, el resultado se informa como «Infinito» |
| Criterio de aceptación | Diferencia no mayor a 0,01 s frente a la hoja de referencia en los 23 tipos de salón (Tabla 5) |
| Estado | Implementado. Verificación matemática por realizar. Corrección pendiente: materiales sin coeficiente (8.2.4.2) |

Fuente: elaboración propia

**Tabla 13. Ficha técnica del módulo de inteligibilidad del habla (M2)**

| Elemento | Descripción |
|---|---|
| Archivos | `Modelo/alcons2.py` (cálculo); `Vista/ventInteligibilidad.py` (formulario); `Vista/ventResultadosInteligibilidad.py` (resultados) |
| Requisitos | RF-08 y RF-10 |
| Propósito | Estimar la pérdida de articulación de consonantes y el nivel de inteligibilidad de la palabra |
| Entradas | Distancia entre hablante y oyente (m); TR en 2000 Hz (s); volumen (m³); superficie total (m²); coeficiente medio de absorción. El factor de directividad se fija en Q = 2 |
| Proceso | Calcula la constante de la sala (ecuación 6) y la distancia crítica (ecuación 7); aplica el tramo del %ALCons que corresponde a la distancia frente a 3,16·Dc (ecuaciones 8 y 9) y asigna el nivel de la escala de seis categorías (6.1.5) |
| Salidas | %ALCons; nivel de inteligibilidad, de excelente a crítico; distancia crítica y constante de la sala; pantalla de resultados con la escala; reporte en PDF de una página |
| Validaciones | Todos los valores mayores que cero; coeficiente medio distinto de 1; mensaje junto al campo |
| Criterio de aceptación | Diferencia no mayor a 0,1 puntos frente a la hoja de referencia; cambio de tramo exactamente en 3,16·Dc (Tabla 5) |
| Estado | Implementado. Corrección aprobada por aplicar: distancia crítica y coeficiente medio (D-022, 8.2.4.2) |

Fuente: elaboración propia

**Tabla 14. Ficha técnica del módulo de base de datos del Bloque H (M3)**

| Elemento | Descripción |
|---|---|
| Archivos | `Datos/salones.py` (datos); `Vista/ventInfoBD.py` (selección y consulta); usa `Controlador/controlTR.py` y `Modelo/calculoRT2.py` |
| Requisitos | RF-09, además de RF-06, RF-07 y RF-10 |
| Propósito | Consultar un tipo de salón del Bloque H y analizarlo sin volver a ingresar sus datos |
| Entradas | Tipo de salón, del 1 al 23 |
| Proceso | Recupera el registro del tipo elegido, muestra sus datos en tarjetas y lo envía al mismo cálculo del módulo de tiempo de reverberación |
| Salidas | Dimensiones, superficies, objetos adheridos y adicionales del aula; resultados y reporte iguales a los de M1 |
| Validaciones | Debe elegirse un tipo de salón antes de iniciar el análisis; mensaje junto a la lista |
| Criterio de aceptación | Los 23 tipos se cargan y se analizan sin errores, y todos sus materiales existen en la tabla de coeficientes (Tabla 5, pruebas de datos) |
| Estado | Implementado. Corrección pendiente: seis tipos con materiales que no existen en la tabla de coeficientes (8.2.4.2) |

Fuente: elaboración propia

**Tabla 15. Ficha técnica del componente de criterios de referencia**

| Elemento | Descripción |
|---|---|
| Archivos | `Modelo/criteriosRT.py` |
| Requisitos | RF-07 |
| Propósito | Comparar el Tr MID del aula con la NTC 4595:2025 y con la BB93 (6.1.4) |
| Entradas | TR de Sabine y de Eyring por banda; volumen del aula |
| Proceso | Calcula el Tr MID de cada modelo; fija el límite de la NTC según el volumen (0,6 s hasta 283 m³; 0,7 s hasta 566 m³; sin requisito por encima) y el de la BB93 (0,8 s). El aula queda dentro de un criterio solo si los dos Tr MID no superan el límite; si la NTC no fija requisito, el veredicto principal usa la BB93 |
| Salidas | Estado «dentro del criterio» o «fuera del criterio» para cada norma, con el límite aplicado |
| Validaciones | Un TR no calculable («Infinito») se informa como no evaluable |
| Criterio de aceptación | Todas las pruebas automatizadas del componente se ejecutan sin fallas |
| Estado | Implementado y probado: ocho pruebas automatizadas superadas el 14 de diciembre de 2026 (8.2.4.1) |

Fuente: elaboración propia

**Tabla 16. Ficha técnica del componente de reporte en PDF**

| Elemento | Descripción |
|---|---|
| Archivos | `Datos/utils/reportePDF.py` (biblioteca ReportLab) |
| Requisitos | RF-10 |
| Propósito | Generar el reporte técnico con los datos y los resultados del análisis |
| Entradas | Resultados del análisis y datos del aula |
| Proceso | Construye el reporte con un sistema visual único: encabezado con logo, título y fecha; pie con numeración de páginas; tablas, y la misma escala de %ALCons de la interfaz. Si el contenido no cabe, abre una página de continuación |
| Salidas | Reporte de tiempo de reverberación: ficha del salón, resultados (gráfica y tabla), análisis acústico y, si se calculó, inteligibilidad. Reporte de inteligibilidad: una página |
| Validaciones | El usuario elige la ubicación del archivo; el software informa si se guardó o si hubo un error; si se cancela, no se genera archivo |
| Criterio de aceptación | Los valores del reporte coinciden con los de la pantalla y el reporte se genera sin errores para los 23 tipos de salón (Tabla 5, pruebas de integración) |
| Estado | Implementado. Prueba de integración automatizada por realizar |

Fuente: elaboración propia

**Tabla 17. Ficha técnica del componente de ayuda**

| Elemento | Descripción |
|---|---|
| Archivos | `Vista/ventAyuda.py` |
| Requisitos | RF-11 y RNF-01 |
| Propósito | Guiar el uso del software a personas sin formación en acústica; cumple la función de manual de usuario (7.4.3.5) |
| Entradas | Tema elegido por el usuario |
| Proceso | Presenta un menú de seis tarjetas; «Cómo empezar» explica el uso en cinco pasos y cada módulo se describe con el esquema entrada, procesamiento y resultado. La escala de %ALCons se toma de la misma fuente que el reporte |
| Salidas | Contenido de ayuda y regreso al inicio |
| Validaciones | No aplica |
| Criterio de aceptación | Por definir con la prueba de usabilidad |
| Estado | Implementado (primera versión). Ampliación del contenido pendiente |

Fuente: elaboración propia

*[Nota de edición: las Tablas 12 a 17 reemplazan las fichas anteriores (Tablas 2
a 5 de este capítulo). Cambios principales: archivos activos en lugar de
`calculoRT.py` y `%alcons.py`, que ya no forman parte del flujo del software;
criterios de aceptación alineados con la Tabla 5 en lugar de comparaciones
con mediciones; fila de estado; fichas nuevas de criterios de referencia y de
ayuda. Las fichas anteriores son responsabilidad de Daniel: confirmar con él
antes de aceptar.]*

##### 8.2.2.5 Diseño de la estructura de los datos

Los datos se organizan en las dos fuentes descritas en 6.1.7: los registros de
los 23 tipos de salón, en diccionarios de Python, y los coeficientes de
absorción, en la fuente de datos en hoja de cálculo. El nombre del material es
la llave que une las dos fuentes.

**Registros de los tipos de salón.** Cada tipo de salón es un registro con la
estructura de la Tabla 18.

**Tabla 18. Estructura del registro de un tipo de salón**

| Campo | Contenido | Unidad | Obligatorio |
|---|---|---|---|
| Tipo | Número del tipo de salón | — | Sí |
| aulas | Aulas que pertenecen al tipo, por ejemplo «101–104» | — | No |
| dimensiones | Largo, ancho y altura | m | Sí |
| materiales | Material base de cada superficie (frontal, trasera, izquierda, derecha, piso y techo) y, por superficie, lista de objetos adheridos con nombre, material y área | m² | Sí |
| objetos_adicionales | Lista de objetos no adheridos con nombre, material y cantidad | Unidades | No |
| inteligibilidad | Distancia de evaluación y coeficiente medio de absorción | m; adimensional | No |

Fuente: elaboración propia

**Coeficientes de absorción.** La hoja de cálculo tiene una fila por material y
una columna por banda de octava, de 125 a 4000 Hz. El software la lee al
iniciar y ofrece sus materiales en las listas de selección del formulario.

**Reglas de integridad.** Las dimensiones deben ser mayores que 1 m; la suma de
los objetos adheridos de una superficie no puede superar su área; todo
material registrado debe existir en la hoja de coeficientes, y cada
coeficiente debe estar entre 0 y 1, salvo excepciones documentadas por el
método de ensayo. Las dos primeras se validan en el software; la tercera no se
cumple hoy en seis tipos de salón y su control se agregará con la corrección
descrita en 8.2.4.2.

*[Nota de edición: con la corrección D-022, el coeficiente medio dejará de
tomarse del registro del salón y se calculará como ᾱ = A/S (ecuación 2);
actualizar la fila «inteligibilidad» de la Tabla 18 cuando se implemente.
Propuesta F-18: diagrama del modelo de datos en PlantUML.]*

#### 8.2.3 FASE DE IMPLEMENTACIÓN

La implementación (7.4.3.3) se realizó en dos etapas, una primera versión
funcional y una etapa de ajustes y mejoras, separadas por la pausa descrita en
7.4.2. El código se gestionó con Git en un repositorio de GitHub[^repo], cuyo
historial permite rastrear cada cambio.

[^repo]: Nota al pie (Insertar > Nota al pie): RAMOS SANDOVAL, Daniel Josué y
MONTILLA VILLANUEVA, Emanuel Antonio. Room Acoustic [software]. Repositorio de
código fuente. GitHub, 2025-2026. Disponible en:
https://github.com/Dramos18/room_acoustic. *POR VALIDAR el formato con
ACADEMIC_STANDARDS.md antes de aceptar.*

##### 8.2.3.1 Primera versión del software

La primera versión reunió los tres módulos de cálculo, la interfaz construida
en Qt Designer, la base de datos de los 23 tipos de salón y la exportación a
PDF. El primer registro del repositorio, del 20 de abril de 2025, ya contiene
esa estructura completa, con setenta archivos organizados en las capas de la
Tabla 10.

*[PENDIENTE: fechas de inicio y fin de la primera versión, y fecha de
reanudación del proyecto (mismo pendiente que 7.4.2).]*

##### 8.2.3.2 Etapa de ajustes y mejoras

Al retomar el proyecto se revisó el código completo antes de modificarlo. La
revisión encontró, entre otros, cuatro problemas: no existía una lista de
dependencias que permitiera reinstalar el software, las rutas a la hoja de
cálculo solo funcionaban en Windows, la base de datos cargaba 21 de los 23
tipos de salón, y la validación del área de los objetos adheridos detectaba el
error sin detener el cálculo. A partir de ese diagnóstico, los cambios se
agruparon en los cuatro frentes de la Tabla 19.

**Tabla 19. Cambios de la etapa de ajustes y mejoras**

| Frente | Cambios | Efecto en los resultados |
|---|---|---|
| Entorno | Versiones de Python y de las bibliotecas fijadas en un archivo de dependencias; rutas válidas en cualquier sistema operativo | Ninguno |
| Corrección de defectos | Incorporación de los tipos de salón 3 y 19 a la lista; la validación de objetos adheridos detiene el cálculo; error controlado si la hoja de coeficientes no se puede leer | Los 23 tipos quedan disponibles |
| Interfaz y reportes | Pantalla de resultados reorganizada; adaptación a varias resoluciones; pantalla propia de resultados de inteligibilidad; base de datos presentada en tarjetas; ayuda; sistema visual único para los reportes; aviso al guardar el PDF | Ninguno en los valores calculados (8.2.4.1) |
| Modelo y criterios | Escala de %ALCons de seis niveles; umbral de 3,16·Dc; criterios de la NTC 4595:2025 y la BB93 | Cambia la interpretación de los resultados, no los valores calculados |

Fuente: elaboración propia

Cada decisión técnica de esta etapa se registró con un identificador, su
fundamento y su estado. La Tabla 20 resume las que afectan el comportamiento
del software.

**Tabla 20. Decisiones técnicas de la etapa de ajustes**

| Decisión | Contenido | Estado |
|---|---|---|
| D-016 | Mover, redimensionar y maximizar la ventana en Linux con el sistema gráfico Wayland | Implementada |
| D-017 | Mensaje de éxito o de error al guardar el reporte en PDF | Implementada |
| D-018 | Sistema visual único para todos los reportes en PDF | Implementada |
| D-019 | Escala de %ALCons de seis niveles (6.1.5) | Implementada |
| D-020 | Umbral entre los tramos del %ALCons en 3,16·Dc | Implementada |
| D-021 | NTC 4595:2025 como criterio principal y BB93 como comparación | Implementada y probada; por incorporar a la versión principal |
| D-022 | Distancia crítica según la ecuación (7) y coeficiente medio ᾱ = A/S | Aprobada; por implementar |

Fuente: elaboración propia

*[PENDIENTE: confirmar si D-019 y D-020 ya tienen el aval del director; si no,
agregarlo a la columna Estado.]*

*[Nota de edición: propuesta F-19: diagrama de secuencia de una evaluación
completa (formulario, controlador, modelo, pantalla de resultados y reporte)
en PlantUML. La Figura 4 del capítulo 7 muestra el proceso general; esta lo
detallaría con los nombres reales de las funciones.]*

#### 8.2.4 FASE DE PRUEBAS Y VERIFICACIÓN

Esta fase sigue el plan de la Tabla 5 (7.4.3.4). A la fecha se han ejecutado
las pruebas de regresión y las pruebas automatizadas del componente de
criterios de referencia. Además, la revisión del código frente al marco
teórico identificó tres inconsistencias que deben corregirse antes de la
verificación matemática. Esa verificación, las pruebas unitarias de los demás
módulos, las pruebas de integración y la prueba de usabilidad están por
realizar.

##### 8.2.4.1 Pruebas realizadas

**Pruebas de regresión.** Cada cambio de la etapa de ajustes que podía
afectar los cálculos se comprobó evaluando los 23 tipos de salón con la
versión anterior y con la nueva del código, y comparando el TR de Sabine y de
Eyring, el %ALCons y la distancia crítica. En todas las comparaciones
registradas los valores fueron idénticos. Esta prueba demuestra que los cambios
no alteraron los resultados; no demuestra que los resultados sean correctos,
que es lo que establece la verificación matemática.

**Pruebas funcionales manuales.** Se recorrió el flujo de cada módulo con y sin
inteligibilidad, la navegación entre pantallas, el guardado del reporte, la
cancelación del guardado y el error de ruta, y la carga de los 23 tipos de
salón desde la base de datos.

**Pruebas automatizadas.** El componente de criterios de referencia cuenta con
ocho pruebas automatizadas, escritas con la biblioteca unittest de Python.
Comprueban el promedio de las bandas medias, el tratamiento de un valor no
calculable, los límites de la Tabla 21 de la NTC 4595:2025, un aula fuera de
la NTC y dentro de la BB93, la exigencia de que ambos modelos queden dentro
del límite, el uso de la BB93 en recintos de más de 566 m³, un caso no
calculable y los textos del veredicto. Las ocho se ejecutaron sin fallas el
14 de diciembre de 2026, con Python 3.13.

##### 8.2.4.2 Inconsistencias detectadas

La revisión del código frente a las ecuaciones del capítulo 6 y a los datos
de partida identificó las tres inconsistencias de la Tabla 21. Las dos
primeras no alteran ningún %ALCons de los 23 tipos de salón con la distancia
de referencia de 1,5 m; la tercera altera el TR de seis tipos y, con él, su
%ALCons.

**Tabla 21. Inconsistencias detectadas en la revisión del software**

| Inconsistencia | Efecto | Corrección | Estado |
|---|---|---|---|
| El software calcula la distancia crítica como 0,21·√(V/TR), expresión que corresponde a la distancia límite (6.1.5), y luego la multiplica de nuevo por 3,16 | El umbral entre los tramos del %ALCons queda entre 5,39 m y 9,32 m, en lugar de 2,08 m a 3,77 m. Con r = 1,5 m ningún %ALCons cambia, pero sí cambiaría a distancias mayores | Calcular Dc con la ecuación (7) | Aprobada (D-022); por implementar |
| La constante de la sala usa un coeficiente medio fijo (0,24) tomado del registro del salón, en lugar del que resulta de sus materiales | R y Dc no corresponden a los materiales del aula | Usar ᾱ = A/S en la banda de 2000 Hz | Aprobada (D-022); por implementar |
| El material «Hormigón Normal» de los tipos 8, 9, 14, 15 y 16 no coincide con «Hormigón normal» de la hoja de coeficientes, y «Escritorios de madera y metal» del tipo 17 no existe en ella; el software les asigna absorción nula sin avisar | El TR queda sobreestimado. En 2000 Hz, con el nombre corregido, el tipo 8 pasa de 1,49 s a 1,42 s; el 9, de 1,78 s a 1,67 s; el 14, de 1,08 s a 1,04 s; el 15, de 1,42 s a 1,35 s, y el 16, de 1,58 s a 1,50 s. El tipo 17 depende del coeficiente que se adopte | Corregir los nombres, asignar al tipo 17 un material con datos publicados y avisar al usuario cuando un material no exista | Por implementar |

Fuente: elaboración propia

Los resultados numéricos de 8.2.4.3 y 8.3 se presentarán después de aplicar
estas correcciones.

##### 8.2.4.3 Verificación matemática

*[PENDIENTE: resultados de la comparación entre el software y la hoja de
referencia para los 23 tipos de salón (Tabla 5), después de las correcciones de
8.2.4.2. Tabla propuesta: tipo de salón; TR de Sabine y de Eyring en 2000 Hz y
Tr MID según el software y según la hoja; diferencia; %ALCons según el
software y según la hoja; diferencia; cumple la tolerancia (sí o no).]*

##### 8.2.4.4 Prueba de usabilidad

*[PENDIENTE: resultados de la prueba con cinco usuarios (Tabla 5). Tabla
propuesta: tarea (evaluar un aula, consultar un salón de la base de datos,
exportar el reporte); usuarios que la completaron; tiempo medio; errores y
dificultades observadas. Si se aplica el cuestionario SUS, agregar su puntaje
y la referencia bibliográfica. Criterio de aceptación por definir antes de la
prueba.]*

#### 8.2.5 FASE DE DOCUMENTACIÓN Y ENTREGA

El manual de usuario se integró en la ayuda del software (Tabla 17), de modo
que la guía está disponible dentro del programa y se actualiza con él. El
código fuente, su historial de cambios y la documentación técnica del
desarrollo se encuentran en el repositorio del proyecto. Completan esta fase
el presente documento y la presentación final ante el comité evaluador.

*[PENDIENTE: licencia de distribución, ejecutable para Windows y versión del
repositorio que corresponde a este documento.]*

### 8.3 APLICACIÓN DEL SOFTWARE A LOS TIPOS DE SALÓN DEL BLOQUE H

*[PENDIENTE: se completa con los resultados posteriores a las correcciones de
8.2.4.2 y a la verificación matemática. Contenido propuesto: (a) tabla de los
23 tipos de salón con volumen, Tr MID de Sabine y de Eyring, estado frente a la
NTC 4595:2025 y a la BB93, %ALCons y nivel de inteligibilidad; (b) gráfica del
Tr MID por tipo de salón con las líneas de 0,6 s y 0,8 s (propuesta F-20);
(c) comparación con los resultados del estudio de 2020 y explicación de las
diferencias (datos de entrada y cálculo de la distancia crítica). El
tratamiento de esas diferencias debe acordarse con el director antes de
redactarlo.]*

### 8.4 SÍNTESIS DE RESULTADOS FRENTE A LOS OBJETIVOS ESPECÍFICOS

La Tabla 22 relaciona cada objetivo específico con los resultados de este
capítulo y con su estado de evidencia actual.

**Tabla 22. Resultados frente a los objetivos específicos**

| Objetivo específico | Resultados | Numerales | Estado |
|---|---|---|---|
| OE1. Algoritmos de cálculo del tiempo de reverberación y de la inteligibilidad | Cálculo del TR con Sabine y Eyring, Tr MID, criterios de referencia y %ALCons | 8.2.1.3, 8.2.3 | Implementado; criterios probados; verificación matemática por realizar después de las correcciones |
| OE2. Interfaz de usuario | Siete pantallas con un patrón visual común, validación junto al campo y ayuda | 8.2.2.2, 8.2.2.3 | Implementado; usabilidad por evaluar |
| OE3. Comprobación del software e informe técnico | Pruebas de regresión y automatizadas; inconsistencias detectadas | 8.2.4 | En curso |
| OE4. Personalización del análisis | Ajuste de los datos del aula, comparación de Sabine y Eyring, reporte en PDF | 8.2.2.4, 8.2.3 | Implementado en parte |

Fuente: elaboración propia

*[PENDIENTE: ajustar las filas OE3 y OE4 cuando se decidan las sugerencias de
redacción de los objetivos (4.2). Con la redacción vigente, OE3 habla de
validar con mediciones reales, lo que no se hará; con la propuesta, de
verificación matemática. OE4 propuesto incluye salida en Excel, que no está
implementada.]*
