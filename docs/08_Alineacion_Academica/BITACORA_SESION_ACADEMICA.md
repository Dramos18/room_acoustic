# Bitácora de la sesión académica (Emanuel)

Registro de la sesión de redacción académica que trabaja con Emanuel sobre
el Google Doc maestro (ver `DOCUMENTO_MAESTRO_GOOGLE_DOCS.md`). Sirve para
que la sesión de Daniel y cualquier sesión futura sepan qué se revisó, qué
se cambió en el documento, qué quedó pendiente y qué se propone para el
software, sin depender de la conversación.

## Reglas de esta sesión

- Rama de trabajo: `feat/criterios-tr-ntc4595` (acordado con Emanuel el
  2026-12-14; el equipo fusionará todo en una sola rama más adelante).
- Alcance: solo contenido académico. No se modifica código. Los cambios que
  convenga hacer en el software se registran como **propuestas** en la
  sección "Propuestas para el software" de esta bitácora; se revisan y se
  deciden desde Claude Code.
- Google Doc: se relee la sección antes de editarla, se avisa a Emanuel qué
  sección se tocará (él coordina con Daniel), se muestra el texto exacto
  y se espera su confirmación cuando el cambio afecta contenido académico,
  metodología o estructura. Se edita en modo sugerencia y solo con clics
  (un atajo de teclado puede escribir texto en el documento).
- Títulos numerados: seleccionar solo el texto del título, nunca el
  párrafo completo (ver HANDOFF 2026-12-14).
- Estados de evidencia según `EVIDENCE_MATRIX.md`, sin usarlos como
  sinónimos. Citas con nota al pie según NTC 1486:2022.

## Entradas

### 2026-12-14 — Retoma del trabajo y diagnóstico

**Estado verificado del Google Doc** (historial de versiones y panel de
sugerencias, revisados el 2026-12-14 a las 16:12):

- Última versión: 2026-12-14, 15:54 (Daniel y Emanuel).
- Aceptados: capítulos 1 a 6, bibliografía y capítulo 7 completo.
- Sugerencias abiertas: solo las 3 de Objetivos (objetivo general,
  objetivos específicos 3 y 4), del 2026-12-04. No se aceptan ni se
  modifican sin instrucción explícita.
- Sin resolver, por decisión del equipo: frase de la Introducción sobre
  "mediciones reales" y frase de la introducción de Resultados sobre
  "mediciones experimentales".

**Hallazgos del diagnóstico que no figuraban en el HANDOFF** (pendientes,
no corregidos):

1. *Introducción* (sin reescribir): además de "mediciones reales", dice
   "modelos matemáticos validados" y "resultados precisos", y atribuye a
   la ISO 3382-1:2009 que un TR mayor de 1 s afecta la inteligibilidad en
   aulas escolares. POR VALIDAR contra la norma (la parte 1 trata salas de
   espectáculos).
2. *Notas y bibliografía* (revisado antes de aceptar el capítulo 7; volver
   a comprobar): Python 3.9 en la nota 10 y en la bibliografía; la nota 2
   fecha la revisión de Durán Urón en 2022 y la bibliografía en 2021; texto
   duplicado "[ConsultadoD.C.[Consultado" en las notas 15 y 16; "nrono."
   en la entrada de Bistafa y Bradley; cita de Wikipedia para %ALCons
   (nota 9).
3. *Capítulo 8*: sin cambios desde el 2026-12-02. 8.1 vacía; 8.3 a 8.5 no
   existen; "Diseño de la estructura de la base de datos" termina en el
   literal "a." (falta la parte del Excel).
4. *Documento frente a `master`*: el documento describe cosas que hoy solo
   están en esta rama o no están implementadas:
   - criterios NTC 4595:2025 + BB93 (solo en esta rama, PR #32);
   - Dc = 0,14·√(Q·R) con ᾱ = A/S (D-022 aprobada, sin implementar);
   - "se verifica matemáticamente con cálculos de referencia" (la hoja de
     referencia de `PLAN_DE_PRUEBAS.md` §4 no existe todavía);
   - salida en Excel (sugerencia del objetivo 4; solo existe PDF);
   - "se distribuirá como software libre" (licencia y ejecutable sin
     decidir).
5. *Estudio de 2020*: el HANDOFF (2026-12-07, punto 3) señala un error de
   cálculo de Dc en ese estudio, del que saldría su calificación de
   inteligibilidad "pobre". Sus resultados se publicaron en 2025 en un
   artículo firmado por el director del trabajo de grado, y hoy el
   Planteamiento y los Antecedentes repiten la calificación "pobre". Cómo
   presentarlo en Resultados debe acordarse con el director antes de
   redactar.
6. *Prototipo HTML* (frente 3 del plan general): si sus mejoras se
   implementan en PySide6 después de tomar las capturas, habrá que
   repetirlas. Decidir si se hace después de congelar el software para la
   tesis.
7. `EVIDENCE_MATRIX.md` y `ACADEMIC_ALIGNMENT.md` no reflejan la nueva
   redacción propuesta de los objetivos 3 y 4; actualizarlos cuando el
   equipo decida esas sugerencias.

**Cambios en el Google Doc en esta entrada:** ninguno.

### 2026-12-14 — Reescritura del capítulo 8 (en modo sugerencia)

Por pedido de Emanuel (16:35 y 16:42) se reescribió el capítulo 8
completo directamente en el Google Doc, como **sugerencias** (lo anterior
queda tachado, nada se aceptó). Texto fuente: `CAPITULO_8_PROPUESTA.md`.

**Estructura sugerida:** 8.1 Introducción · 8.2 Resultados por fase
(Tabla 6) · 8.2.1 Fase de análisis (antes "Fase de análisis y revisión de
antecedentes"; RF Tabla 7, RNF Tabla 8, modelo de cálculo Tabla 9, datos
de partida) · 8.2.2 Fase de diseño (arquitectura Tabla 10, interfaz
Tabla 11, flujo de navegación, fichas Tablas 12–17 que sustituyen las
antiguas Tablas 2–5, estructura de los datos Tabla 18; título 8.2.2.5
renombrado a "Diseño de la estructura de los datos") · 8.2.3 Fase de
implementación (primera versión, etapa de ajustes, Tablas 19–20, nota al
pie al repositorio) · 8.2.4 Fase de pruebas y verificación (pruebas
realizadas, inconsistencias Tabla 21, verificación matemática y usabilidad
como PENDIENTE) · 8.2.5 Documentación y entrega · 8.3 Aplicación a los 23
tipos de salón (PENDIENTE) · 8.4 Síntesis frente a los objetivos
(Tabla 22).

**Figuras:** ninguna se borró; Figuras 7–13 se conservan con notas de
edición. Inventario y propuestas en `FIGURAS_Y_TABLAS_PENDIENTES.md`.

**Estados usados:** "implementado" y "probado" (8 pruebas automatizadas
del componente de criterios, 2026-12-14, Python 3.13). Nada se declara
"verificado matemáticamente" ni "validado experimentalmente".

**Preguntas abiertas para Emanuel y Daniel:**

1. Fechas de inicio y fin de la primera versión y de la reanudación (8.2.3.1
   y 7.4.2).
2. ¿Se hará la prueba de usabilidad con cinco usuarios? (8.2.4.4).
3. ¿D-019 y D-020 tienen el aval del director? (Tabla 20).
4. Cómo presentar el error de Dc del estudio de 2020 (8.3), con el director.
5. Daniel debe confirmar las fichas nuevas (Tablas 12–17).
6. Formato de la cita del repositorio (nota al pie, POR VALIDAR).
7. Filas OE3 y OE4 de la Tabla 22, según se decidan las sugerencias de los
   objetivos.

**Detalles de formato para el paso final en Word:** primera columna
angosta en Tablas 10 y 18; revisar sangrías de las tablas pegadas.

### 2026-12-14 (17:40) — Diseño del capítulo 8 según NTC 1486:2022

Encargo: `PROMPT_REVISION_FORMATO_CAP8.md` (preparado desde la sesión de
Daniel). Todo en modo sugerencia, salvo las propiedades de tabla (Google
Docs las aplica directamente). Durante la sesión el equipo aceptó gran
parte del capítulo 8 y Daniel estuvo editando a la vez.

**A. Títulos de tablas y figuras (caps. 7 y 8)**
- "Tabla 1 Requisitos Técnicos Funcionales" → "Tabla 1. Requisitos técnicos
  funcionales" (sigue la nota de 7.4.3.1: se elimina al aceptar la Tabla 7).
- "Figura 5 Flujo…" → "Figura 5. Flujo de actividades de prueba del software".
- "Figura 6 Diagrama de Componentes – Fase de Implementación Final" →
  "Figura 6. Diagrama de componentes – fase de implementación final".
- Figuras 1 y 3: se quitó el punto final; Fuente de la Figura 1:
  "Elaboración Propia" → "elaboración propia".
- Figuras 7 a 13 ya tenían la sugerencia de Daniel; no se tocaron.
- Los números de figura del capítulo 7 son campos (en el esquema aparecen
  como "Figura ."); el número real lo pone Word.

**B. Estilos**
- Párrafo inicial de 8.2.2.4 y nota de edición tras la Tabla 17: de
  "Título" a texto normal, Arial 12, justificado (la nota, en cursiva como
  las demás).
- Tabla 1 y Figuras 1, 5 y 6 del cap. 7: de "Título" a texto normal
  (Arial; Figura 1 en negrita y 10 pt como las demás del cap. 7).
- Viñetas sueltas delante de Tabla 1 y Figuras 3–5: no se ven en Google
  Docs; quedan para Word (como ya dice el HANDOFF).

**C. Párrafos vacíos**
- Antes de 8.2.2: dos párrafos vacíos de texto normal sugeridos para
  borrar (no se encontró un título vacío de nivel 3; mobilebasic tampoco lo
  muestra).
- Entre Figuras 9–10, 10–11 y 11–12: un renglón vacío cada uno, sugerido
  para borrar.
- Antes de BIBLIOGRAFÍA: siete párrafos vacíos sugeridos para borrar, salto
  de página insertado y título centrado. Sin numeral (texto normal).

**D. Tablas largas** (6, 7, 8, 12–17, 19–22): "Fijar filas de
encabezado = 1" activado; con eso Google Docs desactiva "Permitir que la
fila se desborde por las páginas". En Word: repetir encabezado y agregar
"(Continuación)" en la parte que pasa de página.

**E. Propuesta sin aplicar (requiere confirmación de Emanuel y Daniel):**
pasar las Tablas 12–17 (fichas, ~6 páginas) a un Anexo A y dejar en
8.2.2.4 una tabla resumen (componente, archivos, requisitos, estado).

**F. Señalado sin corregir (decisiones para el paso a Word):**
- Títulos de 3.er y 4.º nivel en mayúscula sostenida en todo el documento;
  la NTC 1486:2022 (4.2.2.2) pide mayúscula inicial para 3.º y 4.º nivel
  (con punto seguido y texto en el mismo renglón).
- En 6.3 los títulos están en Tipo Título ("Normativa Nacional Sobre
  Ruido Y…").
- Python 3.9 en la bibliografía y la nota 10; el capítulo 8 dice 3.13.
- Capturas de las Figuras 8 a 12 con "Activar Windows", de una versión
  anterior.
- Leyendas y fuentes de los caps. 6–7 están en estilo "Título" (aparecen
  en el esquema); las del cap. 8 en texto normal. En Word todas pasan al
  estilo de título de tabla/figura.
- Tamaño de las leyendas: 10 pt negrita (caps. 6–7) frente a 12 pt normal
  (cap. 8); unificar en Word (la NTC indica 12 pt).
- Leyendas separadas de su tabla o figura por salto de página (Tabla 14,
  Figura 12): en Word, "conservar con el siguiente".
- BIBLIOGRAFÍA no tiene estilo de título; en Word debe entrar a la tabla
  de contenido sin numeral.
- Al final del capítulo 8 hay un bloque con el texto del encargo pegado y
  ya sugerido para borrar (no lo escribió esta sesión): aceptar esa
  eliminación.

### 2026-12-18 — Revisión integral del capítulo 7 (Metodología)

Encargo de Emanuel bajo el protocolo de trabajo académico. Detalle completo
(diagnóstico de 15 puntos, texto resultante, figuras, referencias y
pendientes) en `CAPITULO_7_REVISION.md`.

- **Cambios propuestos:** introducción del capítulo; 7.2 con estilo de
  texto normal (estaba en «Título 2»); 7.4 retitulado «Diseño metodológico»
  con tres niveles y correspondencia con los OE; MVC ubicado como decisión
  de la fase de diseño; fechas de la primera etapa y de la reanudación
  tomadas del repositorio; filas R y Dc en la Tabla 2; fila de pruebas de
  regresión en la Tabla 5; correcciones de fidelidad (hoja de referencia
  prevista, no usada; PlantUML no usado en la fase de diseño; criterios de
  referencia en la etapa de ajustes).
- **Figuras nuevas** (Graphviz, en `figuras/`): 1 diseño metodológico, 2
  línea de tiempo con hitos registrados (sustituye el Gantt), 5
  procedimiento de verificación (reemplaza la figura de pruebas).
- **Referencias verificadas:** Hernández Sampieri p. 6, 92, 152-154;
  Sommerville p. 32-33; Manual de Frascati (FECYT, 2018), párr. 2.29 y
  2.32, p. 54 (nota nueva).
- **Google Doc:** **sin cambios**. La API rechazó la escritura («Permission
  denied»): la cuenta conectada solo puede leer. Las 130 sugerencias quedan
  preparadas para aplicarse cuando haya permiso de edición o por el
  navegador.
- **Pendientes:** fecha de inicio de la primera etapa; Kanban en la etapa
  de ajustes; decisión de los OE3/OE4; mención de la IA; títulos de 3.er
  nivel en mayúscula inicial (todo el documento, en Word); nota de
  Bransford y Stein (6.1.7) sin ciudad ni editorial.

### 2026-12-18 (17:10) — Recuperación del trabajo y verificación de acceso

- Inventario en `INVENTARIO_SUGERENCIAS_CAP7.md`: las «~330» son las 326
  operaciones de la primera generación (cambio palabra por palabra) y las
  130 son las mismas modificaciones agrupadas. Ambos lotes se guardaron en
  `herramientas/operaciones/`.
- El Google Doc no cambió desde la lectura base (misma revisión, índices
  idénticos).
- Segundo intento de escritura en modo sugerencia: «Permission denied».
  **Trabajo detenido** hasta que la cuenta conectada tenga permiso.
- Ajuste pendiente para la consolidación: el párrafo de objetivos de 7.4
  debe citar la formulación aprobada y declarar lo no ejecutado (OE3, OE4).

## Propuestas para el software

Ninguna nueva. El capítulo 8 reescrito depende de que se implementen
(en este orden): corrección de nombres de materiales y material del tipo
17, D-022 (Dc con ecuación 7 y ᾱ = A/S), hoja de referencia del plan de
pruebas. Siguen vigentes las del `HANDOFF.md`
(D-022, ᾱ de R, materiales sin coeficiente, plan de pruebas, exportación a
Excel si se aprueba el objetivo 4, distribución).

## Pendientes para la siguiente sesión

- Recibir de Emanuel los ajustes por capítulo, uno por uno.
- Volver a comprobar el punto 2 de los hallazgos sobre el documento
  vigente antes de proponer correcciones.

## 2026-12-18, 21:40 — Aplicación del lote A v2 en el Google Doc

- Aplicado como sugerencias desde Chrome (modo «Sugerencias»): 78/78
  intervenciones del plan de interfaz (= 124 operaciones). Verificado por
  API: capítulo 7 aceptado = esperado; resto del documento idéntico.
- Lote B: solo notas al pie (Frascati nueva; páginas en Hernández Sampieri
  y Sommerville). Pendientes: imágenes (la inserción por URL falla),
  estilo de 7.2 y filas de las Tablas 2 y 5.
- Ninguna sugerencia aceptada; objetivos sin cambios.

## 2026-12-19, 11:00 — Lote B en el Google Doc

- Aplicado como sugerencias: Figuras 1, 2 y 5 (PNG del repositorio, por el
  selector de archivos), estilo del cuerpo de 7.2, estilo de leyendas y
  fila de pruebas de regresión en la Tabla 5 (redactada según la evidencia).
- Detenido en las filas R y Dc de la Tabla 2 por discrepancias entre la
  propuesta, el documento y el código (detalle en el inventario, apartado 9).
