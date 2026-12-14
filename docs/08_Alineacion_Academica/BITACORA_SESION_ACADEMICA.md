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

## Propuestas para el software

Ninguna nueva en esta entrada. Siguen vigentes las del `HANDOFF.md`
(D-022, ᾱ de R, materiales sin coeficiente, plan de pruebas, exportación a
Excel si se aprueba el objetivo 4, distribución).

## Pendientes para la siguiente sesión

- Recibir de Emanuel los ajustes por capítulo, uno por uno.
- Volver a comprobar el punto 2 de los hallazgos sobre el documento
  vigente antes de proponer correcciones.
