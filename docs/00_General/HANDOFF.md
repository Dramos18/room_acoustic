# Handoff

> **Sesión académica (Emanuel), desde el 2026-12-14:** su registro de
> revisiones, cambios al Google Doc, pendientes y propuestas para el
> software está en
> `docs/08_Alineacion_Academica/BITACORA_SESION_ACADEMICA.md`. Esa sesión
> no modifica código; sus propuestas se deciden desde Claude Code.

## CAMBIOS DE CÓDIGO PENDIENTES PARA CERRAR EL CAPÍTULO 8 — marcados 2026-12-24 (sesión de Daniel)

Nada de esto está implementado todavía. Orden recomendado para la próxima
sesión de Claude Code (Daniel lo autoriza). Hacer commits pequeños, uno por
punto, y correr `python -m unittest discover -s tests -v` después de cada uno.

1. **Nombres de materiales (tipos 8, 9, 14, 15 y 16).** En `Datos/salones.py`
   el techo dice `Hormigón Normal`; en `Datos/coefs_absorcion.xlsx` es
   `Hormigón normal`. Corregir el nombre en los datos. Resultado esperado en
   2000 Hz (Sabine): tipo 8 1,49→1,42 s; 9 1,78→1,67 s; 14 1,08→1,04 s;
   15 1,42→1,35 s; 16 1,58→1,50 s.
2. **Material del tipo 17 — DECIDIDO 2026-12-24.** El estudio base
   (Rodríguez y Jimeno, 2020, anexo de aulas) solo registra «20 sillas» para
   el aula 411, igual que para los demás tipos, sin material ni escritorios.
   «Escritorios de madera y metal» se introdujo al armar `salones.py` y no
   existe en la tabla de coeficientes. Decisión: usar `Butaca bien tapizada`
   (el mismo material de los otros 22 tipos) con `cantidad` 20; no se separa
   en madera y metal porque el estudio no da esos datos. El tipo real de
   silla de todo el Bloque H sigue POR VALIDAR. Resultado esperado: Sabine
   [1,79 1,66 1,62 1,38 1,48 1,48] s, Tr MID 1,49 s (Eyring 1,43 s), fuera de
   la NTC y de la BB93, %ALCons 2,74 % (Buena).
3. **Aviso de material inexistente.** Hoy `calcular_absorcion()` ignora en
   silencio un material que no está en la tabla (absorción 0). Validar y
   avisar al usuario (junto al campo, sin ventana emergente, RNF-02), y
   agregar la prueba de datos «todo material de `salones.py` existe en la
   tabla» (PLAN_DE_PRUEBAS §3).
4. **Tipo 18, clave `aula`.** `salonTipo18` usa `'aula': '501'` en lugar de
   `'aulas'`; por eso el reporte PDF (`Datos/utils/reportePDF.py:192`) y la
   base de datos no muestran sus aulas. Cambiar la clave a `aulas` (revisar
   referencias antes; regla de trazabilidad del CLAUDE.md).
5. **D-022 (distancia crítica y ᾱ).** En `Modelo/calculoRT2.py::generar_reporte`
   y `Modelo/alcons2.py`: Dc = 0,14·√(Q·R) (ecuación 7) con
   R = S·ᾱ/(1−ᾱ) y ᾱ = A(2000)/S calculado con los materiales del salón; dejar
   de usar `calcular_dc()` (0,21·√(V/T), que ya es la distancia límite) y el
   `coeficiente_medio` fijo de `salones.py` para R. **Decisión de interfaz
   (2026-12-24):** en M1 y M3 el campo «coeficiente medio»
   (`Vista/ventTiempoReverberacion.py:409`) pasa a dato calculado de solo
   lectura (ᾱ = A(2000)/S, con 3 decimales y la etiqueta «calculado con los
   materiales»), y el PDF lo informa igual; `coeficiente_medio` de
   `salones.py` deja de usarse en el cálculo (no borrar la clave sin buscar
   referencias). En M2 se mantiene como entrada porque no hay materiales.
   Efecto esperado: ᾱ baja de 0,20–0,25 (fijo) a 0,084–0,171 (calculado);
   R baja de 39,8–87,4 m² a 14,5–36,2 m²; Dc pasa de 1,89–2,94 m (0,21·√(V/T))
   a 0,75–1,19 m; el umbral 3,16·Dc queda entre 2,37 y 3,76 m, así que con
   r = 1,5 m el %ALCons de los 23 tipos no cambia (todos en campo cercano).
6. **Pruebas unitarias** según `docs/05_Calidad_y_Validacion/PLAN_DE_PRUEBAS.md`
   y **prueba contra la hoja de referencia**: leer los valores de
   `docs/05_Calidad_y_Validacion/verificacion/Hoja_referencia_23_tipos.xlsx`
   (hoja `Resultados`, `load_workbook(data_only=True)`) y comparar con el
   software, tipo por tipo, con tolerancia 0,01 s en TR y 0,1 en %ALCons.
7. **Script de resultados** `herramientas/exportar_resultados.py` (nuevo):
   evaluar los 23 tipos con el software y escribir (a) CSV de la Tabla 23
   (V, Tr MID Sabine y Eyring, NTC 4595:2025, BB93, %ALCons, nivel),
   (b) CSV del Anexo C (TR por banda), (c) PNG de la Figura 14 (barras del
   Tr MID de Sabine y Eyring por tipo con líneas de 0,6 s y 0,8 s, 300 ppp,
   Arial) y (d) llenar la hoja `Comparacion` de la hoja de referencia.
8. **Integrar ramas.** `docs/cap7-metodologia` ya contiene
   `feat/criterios-tr-ntc4595` (PR #32). Cuando los puntos 1–7 pasen las
   pruebas, abrir un PR de `docs/cap7-metodologia` a `master` (Python 3.13 y
   `requirements.txt` quedan en `master` con eso).

### Hoja de referencia (nueva, 2026-12-24)

- `docs/05_Calidad_y_Validacion/verificacion/Hoja_referencia_23_tipos.xlsx`:
  cálculo independiente (fórmulas de Excel, 5060 fórmulas, sin errores) del
  TR por banda, Tr MID, criterios, ᾱ, R, Dc y %ALCons de los 23 tipos, con el
  modelo corregido. Se reconstruye con `construir_hoja_referencia.py`.
- Contraste ya hecho: coincide con un cálculo independiente en Python
  (diferencia máxima 0,005, redondeo) y, en los 17 tipos sin el error de
  materiales, con el software actual (TR por banda, diferencia máxima
  0,005 s).
- Resultado esperado tras las correcciones (POR CONFIRMAR con el software):
  ningún tipo queda dentro de la NTC 4595:2025 (0,6 s); solo los tipos 5 y
  12 quedan dentro de la BB93 (0,8 s); %ALCons a 1,5 m entre 1,05 % y
  3,34 % (Excelente o Buena) en los 23 tipos (tipo 17 con la decisión del punto 2).

### Contraste con el estudio de 2020 (nuevo, 2026-12-24)

- `docs/05_Calidad_y_Validacion/verificacion/CONTRASTE_ESTUDIO_2020.md`:
  el estudio aplica Dc = 0,14·√(Q/R) (error) en los 23 tipos; con sus
  propios datos bien calculados su %ALCons sería 3,44–9,46 % y no
  13–24 %. Su TR no es reproducible con lo publicado. Nuestro dato más
  sensible: el tipo de silla (46–73 % de la absorción a 2000 Hz).

### Validación de coeficientes (nuevo, 2026-12-24) — DECISIÓN PENDIENTE

- `docs/02_Modelo_Acustico_y_Datos/VALIDACION_COEFICIENTES.md`. Paredes, piso
  y techo respaldados por fuentes; vidrio con forma dudosa (impacto bajo);
  **sillas: punto crítico**. Con sillas comunes (ensayo ISO 354) el Tr MID
  pasa de 0,66–1,65 s a 1,24–3,34 s y ningún tipo cumple BB93.
- Acción del equipo: identificar la silla real del Bloque H (foto, material,
  cojín). Sin eso no se cierran resultados del capítulo 8.
- Para Claude Code, cuando el equipo decida (no antes): añadir a
  `Datos/coefs_absorcion.xlsx` las columnas «Fuente» y «Unidad», cambiar
  «Vidrio» por el valor citado, agregar la silla real con su fuente y
  regenerar la hoja de referencia. Las pruebas de datos deben verificar que
  todo material usado tenga fuente y unidad.

### PENDIENTE DE SOFTWARE: portar el prototipo de interfaz (marcado 2026-12-24, NO implementado)

Referencia: `docs/04_Interfaz_y_Recursos/prototipo/index.html` (botón «Mapa Qt» → «Ver tabla completa» → «Copiar como texto» da la tabla control → objectName → archivo → QSS). Controles NUEVOS: `spinOcupacion`, `labelDatosCalculados`, `botonLimpiar`, `spinOcupacionBD`, `distanciaBD`, `botonEditarEnM1`, `tabCondicion`, `frameVeredicto`, `barraNivelAlcons`, `frameGlosario`, `labelAviso`, `DialogoConfirmacion`, `lineBuscarMaterial`, `tablaMateriales`. Cambios: `coeficienteMedio` del Módulo 1 a solo lectura; escala de `inteligibilidadHabla.ui` según D-019; recurso nuevo `base-de-datos.png`. Hacer después de los puntos de materiales de abajo.

Actualización 2026-12-31 (prototipo v2): la lista vigente de controles es la del «Mapa Qt» del prototipo (195 controles, 49 NUEVOS). Pendientes adicionales:
- `ReportePDF`: gráfica y tabla con aula vacía Y media ocupación (hoy solo una condición), recomendaciones, título con el nombre del aula y opciones de contenido (ficha, glosario).
- `ManejadorObjetoAdicional.limite` de 5 a 10; cantidad por unidad o por m² según el material.
- Widgets nuevos en `Vista/widgets/`: `PlanoAula` (QPainter), `AcordeonItem`, `BarraNivelAlcons`, `AvisoFlotante`, `DialogoConfirmacion`.
- Campos de dimensiones: `QLineEdit` → `QDoubleSpinBox` conservando el objectName.
- Módulo 3: ocupación y distancia fijas (solo lectura).
- Nuevos helpers en `estilo.py`: estiloBotonPrimario/Secundario/Texto, estiloCampo, estiloCampoLectura, estiloSwitch, estiloCheck, estiloChip, estiloItemNav, estiloRail, estiloTabla, estiloAcordeon, estiloTarjetaDato y QToolTip global.
- Prototipo v3 (2026-12-31): riel plegable (QPropertyAnimation), estiloSeccion() sin recuadros, listaProgreso en lugar del índice de secciones, ayuda con LineaTiempoPasos, TarjetaFormula, gráfica anotada y miniaturas del PDF. Pendiente: fotos del equipo para Créditos y documentar el origen de los íconos.

### PENDIENTE DE SOFTWARE: materiales con fuente (marcado 2026-12-24, NO implementado)

Fuente de verdad: `docs/02_Modelo_Acustico_y_Datos/Base_materiales_propuesta.xlsx`
(v3, 53 materiales, contrastada con la base del PTB, hoja Propuesta) y
`VALIDACION_COEFICIENTES.md`, secciones 8 y 9 (fuentes, acciones por
material, criterio por norma y resultados oficiales propuestos). Decisiones del 2026-12-24: ventanas abiertas según el Anexo 3,
sin rejilla en puertas, mesa del docente sin cambio. El vidrio pasó a la
mediana de 6 fuentes tras el contraste con el PTB (sección 9.1). Reemplaza lo marcado
antes en «Validación de coeficientes» y «Estudio fotográfico».
Para Claude Code, cuando Daniel lo apruebe:
1. `Datos/coefs_absorcion.xlsx`: agregar columnas «Fuente» y «Unidad»
   (α por m² / m² por objeto) sin borrar filas existentes, y agregar los
   materiales reales con su fuente: revoque liso pintado, revoque rugoso
   pintado, baldosa cerámica, losa de concreto a la vista, losa de concreto
   liso, cielorraso de placas de yeso con cámara, vidrio de ventana,
   superficie dura (tablero), pupitre de concha plástica (m² por objeto).
   «Ventana abierta» ya existe.
2. `Datos/salones.py`: reasignar los materiales a los nombres nuevos
   (buscar referencias antes; regla de trazabilidad), quitar la ventana
   frontal de 6,2475 m² en los tipos 2, 4–8, 10–13 y 15–23 y la trasera del
   tipo 15, y poner «Ventana abierta» en la frontal de los tipos 1, 3, 9 y 14.
3. Mobiliario: usar «Pupitre de concha plástica» (m² por unidad) con los
   valores de la hoja Propuesta; las variantes I y S son solo de
   sensibilidad para el capítulo 8 (no se implementan en la interfaz).
4. Pruebas: todo material usado debe tener fuente y unidad; resultados
   contra `modelo_materiales_propuesto.csv` (tolerancia 0,01 s).
5. Reemplazar `Datos/coefs_absorcion.xlsx` por la hoja Propuesta de la v3
   (conservar las columnas actuales y agregar «Unidad», «Fuente» y
   «Categoría»); los materiales con «m² por unidad» solo deben poder usarse
   como objetos adicionales (cantidad), no como superficies.
6. α ya viene limitado a 1,00 en la hoja Propuesta (decisión 2026-12-24);
   el cálculo debe respetarlo también si el usuario escribe un valor > 1.
   Nombres sin marca (placa de yeso, espumas tipo A/B, lanas de vidrio).
7. **APROBADO por Daniel (2026-12-24, D-023):** evaluar la NTC
   4595 con media ocupación (numeral 8.4.8) y la BB93 con el aula vacía
   (resultados en `VALIDACION_COEFICIENTES.md` 9.4).
   Requiere en la interfaz un dato de ocupación (por defecto 50 % de los
   puestos) y el material «Persona sentada (estudiante) con su silla».
8. Base del PTB: contrastada (sección 9.1) y guardada como anexo en
   `docs/02_Modelo_Acustico_y_Datos/fuentes/PTB_abstab_wf.xls` (el PTB
   permite descargarla y usarla libremente).

### Prueba de usabilidad

- Protocolo y formatos en `docs/05_Calidad_y_Validacion/usabilidad/`
  (ver CHANGELOG 2026-12-24). La aplica el equipo con 5 personas después
  de los puntos 1–5.
- Criterio de aceptación APROBADO por Daniel (2026-12-24): al menos 4 de 5
  participantes completan cada tarea sin ayuda (80 %) y SUS medio ≥ 68.
- El registro se pasará a un Formulario de Google (respuestas con fecha y
  sin edición posterior) en lugar del Excel; el Excel queda como respaldo
  para el cálculo del SUS. Pendiente de crear.
- Comparación completa software vs. hoja de referencia: después de los
  puntos 1–5 (pendiente, no olvidar).

## Revisión del capítulo 7 desde la sesión de Emanuel — 2026-12-18

- Diagnóstico y texto propuesto en
  `docs/08_Alineacion_Academica/CAPITULO_7_REVISION.md`; figuras 1, 2 y 5 en
  `docs/08_Alineacion_Academica/figuras/F-C7-*` (Graphviz, con PNG y SVG).
- **Aplicado al Google Doc como sugerencias** (18-dic, desde el Chrome de
  Emanuel, modo «Sugerencias»): lote A v2 completo y verificado por API;
  falta que el equipo revise y acepte o rechace. El lote B quedó completo
  el 19-dic: figuras, estilos, fila de regresión, filas R (ec. 6) y Dc
  (ec. 7) de la Tabla 2 con nota sobre D-022 (por implementar), Figura 5 a
  15 cm y Figuras 1 y 2 en versión vertical (`F-C7-01v_*`, `F-C7-02v_*`).
  Ronda final del 19-dic (§10): correcciones de la auditoría aplicadas como
  sugerencias; el 20-dic se sustituyó la Figura 3 sin marca de agua (156
  sugerencias en total). Pendientes: el orden de aceptación de `dg54o78q8pec`, ajustar las tablas
  partidas después de aceptar e incidencias T2, T3, T4 y T6 del capítulo 8.
  Detalle en `INVENTARIO_SUGERENCIAS_CAP7.md`, apartados 8, 9, 9.2 y 10.
- La numeración 7.1–7.4.3.5 y las Tablas 1–5 no cambian: el capítulo 8 las
  cita. Cambia el título de 7.4 («Diseño metodológico») y el orden de las
  figuras del capítulo (1 diseño, 2 línea de tiempo, 3 Kanban, 4 proceso
  MVC, 5 verificación).
- Sin cambios de código.

## Revisión del capítulo 8 desde la sesión de Daniel — 2026-12-14, 17:30

- **Contenido de la sesión de Emanuel verificado contra el código**: primer
  commit del 20-04-2025 con 70 archivos, funciones de la Tabla 9, 8 pruebas de
  `test_criterios_rt.py` aprobadas, volúmenes de 89,1 a 219,1 m³, umbral
  3,16·Dc de 5,39–9,32 m (código actual) frente a 2,08–3,77 m (con D-022) y
  TR de los tipos 8, 9, 14, 15 y 16. Sin errores de contenido.
- **Sugerencias de Daniel encima de las de Emanuel** (sin aceptar): "Tabla 21
  de la NTC" → "NTC 4595:2025 según el volumen del aula"; títulos de 4.º nivel
  en mayúscula inicial; títulos de las Figuras 7 a 13 con el formato "Figura
  N. Título"; nota de 7.4.3.1 (la Tabla 1 queda reemplazada por la Tabla 7);
  BIBLIOGRAFÍA con tilde; entrada del repositorio en la bibliografía.
- **Pendiente de diseño para la sesión de Emanuel**: ver
  `docs/08_Alineacion_Academica/PROMPT_REVISION_FORMATO_CAP8.md`.

## Estado — 2026-12-14, tarde (capítulo 7 ACEPTADO)

El equipo aprobó el capítulo 7 (Metodología) y **todas sus sugerencias
quedaron aceptadas** en el Google Doc. Lo que sigue en esta sección describe
el contenido vigente del capítulo.

- **Encabezados de 4.º nivel.** Al aceptar el reemplazo de los títulos de
  las fases se perdía el numeral (7.4.3.1…). NTC 1486:2022 (4.2.2.2, ver
  `docs/08_Alineacion_Academica/ACADEMIC_STANDARDS.md` §4) exige
  numeración decimal hasta el cuarto nivel, así que el numeral **debe
  quedarse**. Se corrigió: 7.4.3.1 Fase de análisis, 7.4.3.2 Fase de
  diseño, 7.4.3.3 Fase de implementación, 7.4.3.4 Fase de pruebas y
  verificación, 7.4.3.5 Fase de documentación y entrega (numerados, en
  negrita; se quitó la línea "Actividades realizadas:").
- **Causa y método** (para futuras ediciones con Claude en Google Docs):
  una sugerencia que reemplaza un encabezado seleccionando el párrafo
  completo incluye su ¶; al aceptarla, el encabezado se fusiona con el
  párrafo siguiente y pierde lista y estilo. Para cambiar un título numerado:
  seleccionar solo el texto del título (sin el ¶) y reemplazarlo; no
  reemplazar el párrafo entero.
- **Sin aceptar, a propósito (lo sabe el equipo):** las 3 sugerencias de
  Objetivos (objetivo específico 3 y textos de 4.1/4.2) y la frase de la
  Introducción sobre "mediciones reales". Quedan pendientes de decisión.
  No aceptarlas ni modificarlas sin instrucción explícita.
- **Formato menor pendiente (aplicar en la pasada final en Word):** quedan
  viñetas sueltas delante de los títulos de Tabla 1 y Figuras 3, 4 y 5 del
  capítulo 7 (la de Figura 6 ya se quitó). Notas de edición y marcadores
  de figura en cursiva siguen en el texto hasta que se resuelvan.
- Citas del capítulo (nota al pie, NTC 1486): Hernández Sampieri;
  Bransford y Stein (IDEAL); Sommerville; Hunt y Thomas (DRY, en
  Bibliografía); Oberkampf y Trucano (verificación). Sin cambios de
  referencias adicionales en esta sesión.

## Pendiente — 2026-12-14 (capítulo 7, Metodología)

La sesión de redacción reescribió el capítulo 7 del Google Doc como
sugerencias, ya aceptadas (ver la sección anterior). Nueva estructura: 7.1 Tipo y enfoque (tabla
de clasificación), 7.2 Unidad de análisis y fuentes de datos, 7.3
Operacionalización de las variables, 7.4 Marco metodológico integrado
(7.4.1 Método IDEAL, 7.4.2 Desarrollo incremental y tablero Kanban, 7.4.3
Fases del desarrollo: análisis, diseño, implementación, pruebas y
verificación, documentación y entrega). No se modificó código.

### Para Claude Code (software)

1. **Pruebas unitarias**: seguir
   `docs/05_Calidad_y_Validacion/PLAN_DE_PRUEBAS.md` (unittest, casos con
   valores calculados a mano, pruebas de datos, verificación contra hoja de
   referencia de los 23 tipos). Escribir las de Dc y ᾱ después de aplicar
   D-022.
2. **Manual de usuario** dentro de la sección de Ayuda del software. **No
   habrá video demo**; no mencionarlo en ningún entregable.
3. **Prueba de usabilidad** con 5 usuarios, después de las correcciones del
   HANDOFF (plan en PLAN_DE_PRUEBAS.md §6).

### Para el documento (pendientes del equipo)

- Precisar fechas: primera versión (≈ 3 meses), pausa y etapa de ajustes;
  si el tablero Kanban se retomó (nota en cursiva en 7.4.2).
- Figuras por elaborar en PlantUML (marcadas en cursiva en el documento):
  marco metodológico integrado (7.4), cronograma de Gantt (7.4.3) y flujo
  de verificación (7.4.3.4, reemplaza la figura actual de pruebas).
- Trasladar a 8.2.1 la tabla de requisitos funcionales y la figura de la
  lógica del sistema; crear la tabla de requisitos no funcionales.
- Trasladar a 8.2.2 la figura de componentes de la fase de diseño; la de la
  fase de entrega se traslada o se elimina.
- Renumerar tablas y figuras del capítulo al final.
- Siguen sin resolver: frase de la Introducción sobre "mediciones reales",
  sugerencias pendientes del objetivo específico 3 y de 4.1/4.2, e
  introducción de Resultados ("mediciones experimentales").
- Bibliografía: se agregó Hunt y Thomas (1999) para DRY y se quitó la
  entrada de Wikipedia; la nota de LinkedIn sobre IDEAL se eliminó.

## Pendiente para la sesión de Claude Code — 2026-12-07 (Marco Referencial e inconsistencias)

La sesión de redacción académica reescribió el Marco Referencial (6.1, 6.2 y
6.3) del documento de grado como **sugerencias** en el Google Doc compartido.
No se modificó código. Lo siguiente queda para resolver desde Claude Code:

### 1. Distancia crítica de Peutz — CORREGIR (D-022, decisión: Opción A)

Decisión del equipo (2026-12-07): el documento de grado ya está corregido y
el software debe quedar igual.

- Error: `Modelo/alcons2.py::generar_reporte()` usa `calcular_dc()` =
  `0.21 · √(V/TR2000)`. Esa expresión ya es la distancia **límite** de Peutz
  (incluye el factor ≈ 3,16), y `calcular_alcons()` la vuelve a multiplicar
  por 3.16. El factor queda aplicado dos veces.
- Hacer:
  1. Activar `calcular_distancia_critica(Q, R)` = `0.14 · √(Q·R)` (Carrión,
     1998), con Q = 2.
  2. Mantener la frontera `r ≤ 3.16 · Dc` en `calcular_alcons()`.
  3. Dejar de usar `calcular_dc()` para Dc. Si se conserva, renombrarla o
     documentarla como "distancia límite" (revisar referencias antes; regla
     de trazabilidad del CLAUDE.md).
  4. Prueba de regresión sobre los 23 tipos de salón. Resultado esperado con
     r = 1,5 m: %ALCons sin cambios, porque todos siguen en el tramo cercano.
  5. Actualizar ACOUSTIC_MODEL §4.2, D-022 (estado: aprobada) y CHANGELOG.

### 2. ᾱ usado en R — CORREGIR

- Error: `R = S·ᾱ/(1−ᾱ)` toma `inteligibilidad['coeficiente_medio']` fijo de
  `Datos/salones.py` (0,24). Ese valor no sale de los materiales del salón y
  contradice su propio TR: un TR2000 ≈ 1,2 s implica ᾱ2000 ≈ 0,12.
- Lo correcto: ᾱ es el coeficiente medio de absorción del mismo salón y de
  la misma banda con la que se calcula el %ALCons (2000 Hz):
  `ᾱ = A(2000) / S_total`, con A(2000) la absorción total que ya calcula
  `calcular_resultados()` (superficies + objetos adicionales) y S_total la
  superficie interior total.
- Hacer: calcular ᾱ así y pasarlo a R; dejar de usar `coeficiente_medio` de
  `salones.py` para R (conservar la clave si otra parte la lee; verificar).
- Verificación hecha en la sesión académica (cálculo reproducible, no en el
  código): tipo 1 → ᾱ ≈ 0,124 y 3,16·Dc ≈ 3,6 m. El mínimo de 3,16·Dc en los
  23 tipos es ≈ 2,09 m, mayor que 1,5 m: los resultados actuales no cambian.

### 3. Estudio base (Rodríguez y Jimeno, 2020) — análisis para Resultados

No se cambia nada en el documento hasta llegar al capítulo de Resultados.

**Error de cálculo en el estudio base (verificado matemáticamente):**

- Su Dc = 0,019 m coincide con `0.14 · √(Q/R)` (divide en lugar de
  multiplicar): tipos 1, 2 y 3 → 0,019, 0,024 y 0,022 m.
- Con su propio R = 105,82 el valor correcto es Dc ≈ 2,04 m y
  3,16·Dc ≈ 6,4 m > 1,5 m. Corresponde la fórmula de campo cercano, no
  `9·TR`.
- %ALCons corregido con sus propios TR: 3,43 %–9,46 % (tipo 1: 3,75 % con
  Sabine y 3,60 % con Eyring). Clasificación "buena/regular", no "pobre".
  La conclusión de inteligibilidad pobre del estudio viene de ese error.

**Otras inconsistencias internas del estudio base:**

- R no cuadra: 293,04 · 0,24 / 0,76 = 92,5, no 105,82.
- ᾱ = 0,24 contradice su propio TR (que implica ᾱ2000 ≈ 0,06).
- S_total = 293,04 m² frente a 232,74 m² geométricos del tipo 1.
- Tipo 13 a 1000 Hz: Eyring (1,47 s) > Sabine (1,24 s). Es imposible, porque
  Eyring siempre da un TR menor o igual que Sabine.
- La tabla de coeficientes cita una página weebly (fuente débil).

**Diferencias de TR (tipo 1: 1,19 s en el software, 1,89 s en el estudio):**

- Las fórmulas son las mismas. La diferencia está en los datos de entrada
  (coeficientes y mobiliario).
- Sin mobiliario el software da TR2000 = 3,49 s. Las 42 "Butaca bien
  tapizada" dominan la absorción.
- El tipo 17 va al revés: 2,74 s en el software frente a 1,69 s en el
  estudio. Causa verificada: material sin datos (punto 4).
- Ningún TR puede declararse correcto hasta validar los datos (puntos 4 y
  5). El método de cálculo del software sí es correcto.

### 4. Materiales que no existen en la tabla de coeficientes — CORREGIR (error verificado)

`calcular_absorcion()` omite sin aviso cualquier material que no esté en
`Datos/coefs_absorcion.xlsx` (`if material in coeficientes`), así que su
absorción queda en 0 y el TR sale más alto de lo que corresponde. Se
verificó con los 23 tipos:

| Tipo | Material en `salones.py` | Problema | TR 2000 Hz actual → con el nombre corregido |
|---|---|---|---|
| 8 | Techo: `Hormigón Normal` | En el Excel es `Hormigón normal` (mayúscula) | 1,49 s → 1,42 s |
| 9 | Techo: `Hormigón Normal` | Igual | 1,78 s → 1,67 s |
| 14 | Techo: `Hormigón Normal` | Igual | 1,08 s → 1,04 s |
| 15 | Techo: `Hormigón Normal` | Igual | 1,42 s → 1,35 s |
| 16 | Techo: `Hormigón Normal` | Igual | 1,58 s → 1,50 s |
| 17 | 20 × `Escritorios de madera y metal` | No existe en el Excel: las 20 sillas aportan 0 | 2,74 s → depende del coeficiente que se adopte |

Esto explica la anomalía del tipo 17 (2,74 s frente a 1,69 s del estudio
base): no es un problema del modelo sino un material sin datos.

Hacer:
1. Corregir `Hormigón Normal` → `Hormigón normal` en los tipos 8, 9, 14,
   15 y 16 (o normalizar mayúsculas al buscar).
2. Tipo 17: agregar al Excel un material de pupitre/silla escolar con
   valores **por unidad** (m² por silla) de una fuente publicada, o
   asignar uno existente que corresponda al mobiliario real.
3. Validación: si un material de un salón o del formulario no existe en la
   tabla, avisar al usuario (o lanzar error) en lugar de sumar 0.
4. Prueba automatizada: todos los materiales de los 23 tipos existen en la
   tabla de coeficientes.
5. Regresión de RT y %ALCons de los 23 tipos; registrar los valores que
   cambian en CHANGELOG.

### 5. Tabla de coeficientes de absorción (POR VALIDAR, se revisa con el equipo)

- `Datos/coeficientes.xlsx` (223 materiales, **no se usa** en el cálculo)
  coincide con la compilación "Tablas de Absorción" del curso de
  Acondicionamiento Acústico de la FADU (Universidad de la República,
  Uruguay). `Datos/coefs_absorcion.xlsx` (39 materiales, el que usa el
  software) es un subconjunto con nombres del mercado argentino. Ninguna
  de las dos es fuente primaria: hay que identificar y citar la fuente
  publicada de cada valor (p. ej. libros de texto de acústica o ensayos
  ISO 354) antes de presentarlos como datos verificados.
- Ampliar `coefs_absorcion.xlsx` con los materiales que faltan (pupitres,
  sillas escolares, butaca de madera, personas) desde una fuente
  publicada, conservando nombres y columnas actuales.
- **Objetos por unidad.** El documento (6.1.2, ecuación 1) y el código
  (`cantidad × coef`) tratan sillas y mesas como área de absorción
  equivalente por objeto (m² por unidad). Es lo correcto, y el equipo lo
  confirma. La compilación FADU no declara unidades para las filas de
  butacas: confirmar con la fuente primaria que esos valores son m² por
  unidad y no coeficientes por m².
- **Tipo de silla real del Bloque H**: sin confirmar (tapizada o pupitre).
  Si no son tapizadas, "Butaca bien tapizada" sobrestima la absorción y el
  TR real sería mayor. Pendiente del equipo.
- La mesa del docente se registra como `Madera compensada sin cámara`
  (coeficiente por m²) con cantidad 1. Revisar si debe ser área × coef.

### 6. Coherencia con el documento de grado

- Estado del Google Doc (2026-12-07): sugerencias aceptadas hasta el Marco
  Legal (capítulos 1 a 6) y en la bibliografía. Quedan como sugerencias
  solo las tres de Objetivos (4.1 y 4.2) y las dos de Metodología (7.1).
  En 6.1.5 se sugirió apoyar la formulación de Dc en Carrión y no en el
  estudio de 2020. Ese estudio se usa como antecedente y fuente del
  levantamiento de las aulas, no como fuente de fórmulas o datos.
- El Marco Teórico ya describe el modelo correcto (ecuaciones 1 a 9). Cuando
  se implementen los puntos 1, 2 y 4, el software queda alineado con él.
- Metodología (7.1): queda como sugerencia la frase matizada "verificación
  del software … con cálculos de referencia y con el estudio de 2020 … sin
  mediciones en sitio" y se retiró la nota FUENTE PENDIENTE. Pendientes de
  decisión del equipo (no se tocaron): la frase de la Introducción sobre
  "mediciones reales", el objetivo específico "Validar el software mediante
  mediciones reales…", la viñeta "Validación con salones reales del bloque
  H" (7.2.3.4) y la introducción de Resultados ("mediciones
  experimentales"). Según EVIDENCE_MATRIX, lo que existe es "verificado
  matemáticamente", no "validado experimentalmente".
- Bibliografía: la entrada ANSI/ASA S12.60:2010 no se agrega.
- Escala de %ALCons: "aceptable" de Carrión aparece como "regular" en el
  software. Si se prefiere, unificar el rótulo en la interfaz y el PDF.

## Pendiente para la sesión de Claude Code — 2026-12-04 (D-021 y diseño)

El cambio D-021 (criterios de referencia del Tr MID: NTC 4595:2025 principal,
BB93 comparación) se implementó desde la sesión de redacción académica en la
rama `feat/criterios-tr-ntc4595` (PR #32), **sin fusionar**. El equipo lo
revisará y ajustará desde Claude Code antes de fusionarlo. La sesión
académica no vuelve a editar el software salvo pedido expreso.

### 1. Revisar y cerrar el PR #32

- Revisar el diff completo (`Modelo/criteriosRT.py`, `Modelo/calculoRT2.py`,
  `Vista/ventGraficaRT.py`, `Datos/utils/reportePDF.py`,
  `Vista/ventInteligibilidad.py`, `Vista/ventAyuda.py`,
  `tests/test_criterios_rt.py`) y la decisión D-021 en `DECISIONS.md`.
- Repetir la verificación: `python -m unittest tests.test_criterios_rt`;
  resultados de los 23 salones idénticos a `master`; capturas de resultados
  (tipo 1, tipo 5, recinto > 566 m³); PDF; arranque de `main.py`.
- Decidir si se fusiona tal cual o con los ajustes del punto 2.

### 2. Mejoras de diseño propuestas (pendientes de decisión del equipo)

Pantalla de resultados de RT (`Vista/ventGraficaRT.py`):
- La gráfica queda desplazada hacia abajo y deja un espacio vacío en la parte
  superior de la columna izquierda (1366×768). Alinearla arriba o centrar el
  conjunto.
- El veredicto "DENTRO / FUERA DEL CRITERIO" ocupa mucho ancho en tipografía
  VALOR; evaluar un tamaño menor o dividirlo en dos líneas.
- La línea con los dos criterios (NTC y BB93) se puede convertir en dos
  "chips" o mosaicos pequeños, con el mismo lenguaje de `_tile_trmid`, en vez
  de texto plano con `<br>`.
- En la tabla por banda, considerar una columna o marca que indique qué
  bandas superan el criterio.

Gráfica (`Modelo/calculoRT2.py::graficar_rt60`):
- La leyenda en `upper right` puede tapar las curvas en salones con TR alto;
  evaluar `loc="best"` o leyenda fuera del área de trazado.
- Las etiquetas de 125 y 250 Hz se solapan en el eje X (escala lineal);
  evaluar eje logarítmico o posiciones equiespaciadas por banda.

Reporte PDF (`Datos/utils/reportePDF.py`):
- Ajustes de diseño a definir por el equipo en la página 3 (tarjetas,
  tabla de criterios, semáforo y caja de conclusión) para mantener la
  jerarquía visual de D-018.
- Verificar en un visor real (Adobe/Chrome) que "m³", "m²" y "≤" se ven
  bien: la fuente Helvetica no se incrusta y el visor de pruebas del
  entorno de la sesión no mostró los superíndices (el texto sí está en el PDF).

### 3. Cambios derivados de los objetivos del documento de grado (2026-12-04)

El equipo ajustó la redacción de los objetivos específicos en el Google Doc
(pendiente de aceptar como sugerencia). El software debe quedar alineado:

- **Objetivo específico 4 → exportar resultados a Excel.** Nueva redacción:
  "Permitir la personalización del análisis acústico, mediante el ajuste de
  los parámetros del aula, la presentación comparativa de los modelos de
  cálculo de Sabine y Eyring y la elección del formato de salida (PDF o
  Excel)." Hoy solo existe PDF. Implementar la exportación a `.xlsx` de los
  resultados de RT (por banda, Sabine y Eyring, Tr MID y criterios D-021) y,
  si aplica, de %ALCons. `openpyxl` ya es dependencia del proyecto (no hace
  falta otra librería). Agregar el botón junto a "Generar PDF" en M1/M3 y M2.
  **No** se agrega selección de modelo: el software calcula siempre Sabine y
  Eyring para compararlos; esa es la decisión del equipo.
- **Objetivo específico 3 → verificación matemática, no validación
  experimental.** Nueva redacción: "Verificar matemáticamente el software,
  mediante la comparación de sus resultados con cálculos de referencia, y
  generar un informe técnico sobre su usabilidad y precisión." Actualizar
  `docs/08_Alineacion_Academica/EVIDENCE_MATRIX.md` y `ACADEMIC_ALIGNMENT.md`
  con la nueva redacción. La validación experimental queda declarada como
  limitación y trabajo futuro, no como objetivo incumplido.
- **Distribución (decisión pendiente del equipo).** Recomendación: licencia
  MIT (archivo `LICENSE`), repositorio público y un ejecutable de Windows
  generado con PyInstaller (modo carpeta, `--onedir`) publicado en GitHub
  Releases. PySide6 es LGPLv3: incluir el texto de la LGPL y un aviso de uso
  de PySide6/Qt junto al ejecutable. No elegir licencia ni publicar sin
  confirmación del equipo.

Condición de ocupación (D-021, pendiente):
- La NTC fija sus valores con media ocupación y la BB93 con el salón
  desocupado. Decidir si el software indica explícitamente con qué condición
  se calculó cada salón (algunos perfiles usan "Área de audiencia ocupada").

## Continuidad vigente — 2026-11-27

Esta sección reemplaza el orden de prioridades de las notas históricas que siguen. Antes de implementar, verificar el estado local, la rama y el commit; la documentación de esta rama no significa que el entorno local del desarrollador esté sincronizado.

### Lectura mínima antes de intervenir

1. README.md, CLAUDE.md y AI_RULES.md.
2. docs/INDEX.md y docs/CURRENT_STATE.md.
3. docs/ARCHITECTURE.md y docs/MODULES_SPECIFICATION.md.
4. docs/ACOUSTIC_MODEL.md y docs/ACADEMIC_ALIGNMENT.md.
5. docs/ACOUSTIC_DATA_CATALOG.md y docs/SOFTWARE_VALIDATION.md.
6. docs/DECISIONS.md, docs/TESTING.md y el historial pertinente de docs/CHANGELOG.md.

### Siguiente secuencia de trabajo recomendada

1. **Cerrar la procedencia de datos:** recuperar planos/fichas de levantamiento y fuentes de coeficientes; completar trazabilidad en ACOUSTIC_DATA_CATALOG.md. No inventar fuentes ni normalizar nombres sin comprobar su efecto.
2. **Cerrar trazabilidad bibliográfica de Peutz:** el equipo ya confirmó 3,16 × Dc como umbral de transición (D-020); el código ya lo implementa. Actualizar el Word para que describa 3,16 × Dc y consultar las fuentes primarias para verificar las expresiones de Dc y R. La Dc activa es 0,21 · sqrt(V / TR_2000Hz); 0,14 · sqrt(Q · R) permanece como alternativa definida pero no utilizada. No cambiar el código sin evidencia y decisión nuevas.
3. **Construir pruebas automatizadas:** caracterizar geometría, absorción, Sabine, Eyring, Peutz y D-019 con casos de referencia independientes. Mantener TESTING.md como protocolo manual hasta automatizarlo.
4. **Ejecutar la matriz de integración:** M1, M2, M3, carga de Excel, reportes PDF y errores. Registrar commit, entorno, resultados y evidencias en SOFTWARE_VALIDATION.md.
5. **Validación experimental:** realizar mediciones independientes en las aulas requeridas y calcular errores/incertidumbre. No declarar cumplidos los umbrales académicos sin registros.
6. **Reconciliación documental restante:** revisar CODEBASE_AUDIT.md y documentos de requisitos para separar hallazgos vigentes, resueltos e históricos. Mantener CHANGELOG cronológico.

### Límites de intervención

- No alterar fórmulas, coeficientes, perfiles de aulas ni umbrales sin decisión explícita y comparación de impacto.
- No presentar inspección estática, regresión o pruebas de UI como validación experimental.
- No modificar datos del tipo 18 ni los libros Excel hasta revisar consumidores y fuentes.
- No hacer refactorizaciones amplias antes de contar con pruebas de caracterización.
- Todo cambio debe quedar asociado a commit, evidencia y documentación actualizada.

---

## Estado actual

El proyecto está funcionalmente avanzado pero todavía en evolución.

La prioridad actual es preparar una base sólida para que Claude pueda
intervenir en el código de manera segura, trazable y verificable.

## Próxima sesión de Claude

Claude debe comenzar por:

1.  verificar `git status`;
2.  verificar rama y remoto;
3.  leer `CLAUDE.md`;
4.  leer `AI_RULES.md`;
5.  leer `docs/00_General/PROJECT_CONTEXT.md`;
6.  leer `docs/00_General/CURRENT_STATE.md`;
7.  leer `docs/01_Arquitectura_y_Desarrollo/ARCHITECTURE.md`;
8.  leer `docs/02_Modelo_Acustico_y_Datos/ACOUSTIC_MODEL.md`;
9.  hacer un mapa de dependencias;
10. identificar puntos de entrada;
11. identificar código duplicado;
12. proponer una estrategia de pruebas;
13. NO hacer una gran refactorización todavía.

## Primera meta técnica

Construir una línea base reproducible: - instalación; - ejecución; -
prueba de humo; - casos acústicos de referencia; - generación de PDF; -
navegación principal.

## Regla de continuidad

Antes de continuar trabajo iniciado por otra sesión, Claude debe revisar
el estado real del repositorio y no confiar únicamente en el resumen de
una conversación anterior.

## Próximos pasos (actualizado 2026-09-18)

**Reportes PDF (UX-07, 2026-09-19):** estandarizados en
`Datos/utils/reportePDF.py`; ver `docs/03_Modulos_y_Requisitos/REPORTS.md` antes de tocarlos.
Pendiente de revisión visual del equipo (sin commit al cierre de esta
sesión).

Orden acordado: primero cerrar cada módulo, tomando el Módulo 1 como
referencia visual.

1. **Módulo 2 — Inteligibilidad**: ✅ cerrado visualmente (bloque M2-UX,
   2026-10-11). Formulario con barra superior/inferior y botón "Atrás"
   alineados al patrón de `docs/04_Interfaz_y_Recursos/UI_INVENTORY.md`, flechas de los 5
   `QDoubleSpinBox` corregidas, validación inline (no bloqueante), y
   pantalla de resultados propia (`Vista/ventResultadosInteligibilidad.py`,
   ya no `QMessageBox`) con la escala de %ALCons de 6 niveles (D-019)
   visible junto al resultado. Detalle completo en `docs/06_Historial_y_Decisiones/CHANGELOG.md`.
   Pendiente, señalado pero no resuelto en este bloque: verificar en
   pantalla real la responsividad de las 3 columnas del formulario
   (`frame_GuiaValores`/`frame_form`/`frame_escala`) en ventanas angostas;
   dos iconos opcionales recomendados (`distanciaPeople.png`, `info.png`,
   ver `docs/04_Interfaz_y_Recursos/RESOURCES.md`) sin implementar, exigirían tocar
   `frame_GuiaValores`.
2. **Módulo 3 — Base de Datos**: ✅ cerrado visualmente (auditoría +
   bloque M3-UX, 2026-10-11). Validación inline junto al ComboBox (ya no
   `QMessageBox.Critical`) y botón "Ir al Inicio" añadido al pie (no
   existía; construido en Python sin tocar `infoBD.ui`), ambos al mismo
   patrón de M1/M2. Resultados: sigue reutilizando `VentanaGraficaRT` (la
   de Módulo 1), decisión correcta, no una carencia. Detalle completo en
   `docs/04_Interfaz_y_Recursos/UI_INVENTORY.md`.
   Pendiente real: icono temático propio (hoy `logoBN.png`); considerar
   `base-de-datos.png` (`docs/04_Interfaz_y_Recursos/RESOURCES.md`) cuando el equipo lo aporte. De
   menor prioridad, sin resolver a propósito (bajo riesgo de cambiar algo
   visualmente sin necesidad): migrar `frameTop`/`frameBottom` a los
   helpers de `estilo.py`.
3. **Ventana**: ✅ implementada (D-016, 2026-10-11). Mover y redimensionar vía
   `startSystemMove()`/`startSystemResize()` (en vez de `move()`, que no
   funciona en Wayland), maximizar/restaurar corregido (usa
   `isMaximized()` directamente), y cursor de redimensión al pasar por el
   borde antes de hacer clic. Todo en `Vista/ventanaBarraTitulo.py`
   (commits `e1adca8`, `13efea8`). Detalle completo en `docs/06_Historial_y_Decisiones/CHANGELOG.md`
   y `docs/06_Historial_y_Decisiones/DECISIONS.md`.
4. **Feedback al guardar el PDF**: ✅ implementada (D-017, 2026-10-11).
   `ReportePDF.reporte_tiempo_reverberacion` (M1 y M3) ya muestra el mismo
   `QMessageBox` de éxito/error que ya tenía `reporte_inteligibiliad` (M2).
   Detalle en `docs/06_Historial_y_Decisiones/CHANGELOG.md` y `docs/06_Historial_y_Decisiones/DECISIONS.md`.
5. **Iconos**: el equipo agrega los recursos que vea necesarios en
   `Recursos/iconos/` y los registra en `docs/04_Interfaz_y_Recursos/RESOURCES.md` (sección 8).
6. Pendientes P3 del Módulo 1 en `docs/06_Historial_y_Decisiones/CHANGELOG.md` (eje logarítmico del
   gráfico, iconos de inicio/guardar, etc.).
7. **Ayuda**: ✅ implementada V1 (2026-10-11). `botonAyuda` del Inicio
   (antes sin conectar) ahora abre `Vista/ventAyuda.py` (`VentanaAyuda`),
   guía interactiva construida en Python puro, sin `.ui` nuevo: menú de
   6 secciones, stepper para "Cómo empezar", componente de flujo
   Entrada→Procesamiento→Resultado reutilizado en Tiempo de
   Reverberación/Inteligibilidad/Base de Datos/Resultados y PDF, escala
   de %ALCons tomada de `NIVELES_ALCONS` (D-019, sin duplicar umbrales).
   Responsive real (3→2→1 columnas, stepper/flujos de horizontal a
   vertical) verificado en 1920×1080, 1366×768, 800×600 y 500×800. No se
   tocó M1, M2, M3, el modelo, D-019, el PDF ni D-016. Detalle completo
   en `docs/04_Interfaz_y_Recursos/UI_INVENTORY.md`.
   Pendiente real, señalado a propósito para una fase posterior:
   refinamiento visual (consistencia de fondo/superficie, transparencias
   y bordes entre componentes) y ampliación de contenido — no bloqueante.

Reglas vigentes para continuar: no tocar fórmulas ni datos; reutilizar antes
de crear (estilos, iconos, constantes); sin emojis; ajustes por código sin
regenerar `.ui` (D-011); verificar tras cada bloque (`docs/05_Calidad_y_Validacion/TESTING.md`); no
hacer commit sin revisión visual del usuario.

