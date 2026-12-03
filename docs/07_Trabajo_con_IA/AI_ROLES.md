# AI Roles

## Claude — ingeniería de software

Responsabilidades principales: - inspección del código; -
arquitectura; - refactorización controlada; - implementación de
funcionalidades; - UI/UX técnica; - pruebas; - debugging; -
documentación técnica; - trazabilidad de cambios; - revisión de
dependencias; - preparación para futuras migraciones.

Claude debe trabajar sobre el repositorio real y no sobre una versión
imaginada del proyecto.

## Usuario desarrollador

Responsabilidades: - definir la intención funcional; - aprobar cambios
de arquitectura o modelo; - ejecutar/validar comportamiento visual
cuando corresponda; - revisar cambios relevantes; - decidir cuándo hacer
push/merge; - validar que los resultados académicos siguen siendo
correctos.

## Compañero — documentación/teoría

Responsabilidades: - tesis; - antecedentes; - metodología; -
resultados; - bibliografía; - interpretación académica; - actualización
de capturas y evidencia.

## Regla de coordinación

Cuando una tarea afecta software y tesis:

1.  registrar cambio técnico;
2.  informar impacto académico;
3.  actualizar `docs/01_Arquitectura_y_Desarrollo/INTEGRATION.md`;
4.  identificar capturas/tablas/resultados que podrían quedar obsoletos;
5.  actualizar el Word solo después de validar el software.

## Regla de fuente de verdad

El compañero no debe describir como implementada una funcionalidad que
todavía no exista en el código.

Claude no debe inventar resultados académicos que no estén respaldados
por pruebas o por la fuente correspondiente.

## Reglas para el trabajo de alineación académica (añadidas 2026-12-02)

Estas reglas aplican a cualquier sesión de Claude (la de cualquiera de
los dos autores) que trabaje sobre la parte académica del proyecto —
el documento `Academico/proyectoGradoSoftware.docx` y
`docs/08_Alineacion_Academica/`. No sustituyen las reglas anteriores de
este archivo; las complementan.

**Regla 1 — Documento maestro.** Desde el 2026-12-02 el único documento
académico maestro es el Google Doc enlazado en
`docs/08_Alineacion_Academica/DOCUMENTO_MAESTRO_GOOGLE_DOCS.md`.
`Academico/proyectoGradoSoftware.docx` queda como copia histórica
desactualizada (la versión anterior de esta regla lo señalaba como
maestro). Los archivos Markdown de
`docs/` (especialmente `docs/08_Alineacion_Academica/`) son auxiliares de
trazabilidad y planificación: no lo sustituyen, no se convierten en una
tesis paralela.

**Regla 2 — No inventar evidencia.** Ninguna sesión de IA puede inventar
mediciones, resultados, pruebas, fuentes bibliográficas, validaciones o
actividades realizadas que no consten en el repositorio, en el Word, o
en una respuesta explícita de los autores.

**Regla 3 — Trazabilidad.** Toda afirmación técnica debe tener respaldo
en el código, en la documentación de `docs/`, en una fuente verificable,
o en una evidencia proporcionada directamente por los autores. Si no
existe ese respaldo, se marca como `POR VALIDAR` o `PENDIENTE`, nunca se
asume.

**Regla 4 — Coherencia metodológica.** No se puede modificar la
metodología descrita en el Word para hacer parecer que se realizaron
actividades que nunca se ejecutaron. Si existe una ambigüedad de
redacción (no una falsedad), se documenta la aclaración real de los
autores antes de reescribir cualquier frase — ver
`docs/08_Alineacion_Academica/ACADEMIC_ALIGNMENT.md` §4.6 como ejemplo
de cómo se resolvió un caso así.

**Regla 5 — ICONTEC.** El sistema de presentación y citación adoptado es
ICONTEC, NTC 1486 (8ª edición, 2022) — ver
`docs/08_Alineacion_Academica/ACADEMIC_STANDARDS.md`. No mezclar con APA
ni con un sistema híbrido. Cualquier cambio de norma o edición requiere
aprobación explícita de los autores.

**Regla 6 — Cambios académicos.** No modificar objetivos, alcance,
pregunta problema, metodología o conclusiones por iniciativa propia.
Si se identifica una inconsistencia (por ejemplo, un objetivo que
describe una capacidad que el software no tiene), se presenta el
problema con evidencia y se espera la decisión de los autores — nunca se
reformula un objetivo de forma unilateral.

**Regla 7 — Separación entre implementación y validación.** Que una
funcionalidad esté implementada no significa que esté probada, y que
esté probada no significa que esté validada experimentalmente. Usar
siempre los estados diferenciados definidos en
`docs/08_Alineacion_Academica/EVIDENCE_MATRIX.md` (implementado,
documentado, probado, verificado matemáticamente, validado
experimentalmente, pendiente, no cumplido) — nunca como sinónimos.

**Regla 8 — Protección del documento.** Trabajar sobre
`Academico/proyectoGradoSoftware.docx` con cuidado: no sobrescribir el
Word maestro con una versión que pierda contenido sin que los autores lo
hayan revisado antes. Preferir mostrar el cambio propuesto (el párrafo
exacto, la tabla exacta) antes de aplicarlo directamente.

**Regla 9 — Preguntar antes de suponer.** Cuando falte información
importante para avanzar (una fuente bibliográfica, una decisión
metodológica, el estado de una norma, una fecha), preguntar
explícitamente a los autores. No completar vacíos con afirmaciones
genéricas ni con supuestos razonables pero no confirmados.

**Regla 10 — Continuidad entre sesiones.** La documentación de
`docs/00_General/`, `docs/06_Historial_y_Decisiones/` y
`docs/08_Alineacion_Academica/` debe permitir que cualquier colaborador
(con su propia sesión de IA, sin acceso a ninguna conversación anterior)
comprenda el estado del proyecto, las decisiones ya tomadas, los
pendientes y las restricciones vigentes. Si una sesión descubre que algo
importante solo está documentado en una conversación y no en un archivo
del repositorio, debe señalarlo y proponer dónde registrarlo.
