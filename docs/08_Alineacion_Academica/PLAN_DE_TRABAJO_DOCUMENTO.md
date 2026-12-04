# Room Acoustic — Plan de trabajo para terminar el documento de grado

Fecha: 2026-12-02 · Autores: Daniel Ramos y Emanuel Montilla

Versión editable y con comentarios: https://claude.ai/artifact/5xnpRnv5pnda7yzw9dpVgq. Esta copia en el repositorio es para consulta. Si las dos versiones difieren, prevalece la editable.

Antes de seguir redactando, este plan propone revisar todo lo que ya está escrito, fijar la estructura final del documento y repartir el trabajo entre Daniel y Emanuel en siete fases (0 a 6). El objetivo es terminar el documento de grado sin reescribir dos veces y sin perder el trabajo ya hecho.

## Punto de partida

El software ya funciona; el documento está completo en sus capítulos teóricos, pero le faltan los resultados y el cierre, y sus capturas y diagramas describen una versión anterior de la aplicación.

- **Documento maestro:** el [Google Doc compartido](https://docs.google.com/document/d/1VGd8Wu0TrkfYjvdgiXQ3iOFWhgYV9s-VshYOKDywAUM/edit), desde el 2026-12-02. El archivo `Academico/proyectoGradoSoftware.docx` del repositorio quedó desactualizado.
- **Software:** el Módulo 1 (Tiempo de Reverberación), el Módulo 2 (Inteligibilidad), el Módulo 3 (Base de Datos del Bloque H) y la Ayuda V1 están implementados. Los reportes PDF están estandarizados.
- **Completo, solo con correcciones puntuales:** capítulos 1 a 7 y la Fase de Diseño (8.2).
- **Por escribir:** Fase de Análisis (8.1, solo tiene el título), Fase de Implementación (8.3), Fase de Prueba (8.4), Fase de Implementación Final (8.5), Conclusiones y Recomendaciones.
- **Títulos sin contenido:** Dedicatoria, Agradecimiento, Glosario y Resumen. La tabla de contenido termina en el capítulo 7.
- **Desactualizado:** las capturas de pantalla, los diagramas de arquitectura y navegación, y las fichas técnicas de las Tablas 2 a 5.
- **Plazo:** la sustentación se estima entre 1 y 2 meses después del 2026-12-02 (`ACADEMIC_ALIGNMENT.md` §10). La fecha exacta está pendiente de confirmar.

## Principios de trabajo

Se trabaja el contenido en el Google Doc, el formato al final y nunca se afirma algo que no tenga respaldo.

1. **Una sola fuente:** se edita únicamente el Google Doc. Nadie trabaja en copias paralelas.
2. **Contenido primero, formato al final:** se sigue el protocolo `PROTOCOLO_FORMATO_FINAL.md` de esta carpeta. Se usan estilos de título, notas al pie para citar y títulos uniformes de tablas y figuras.
3. **Sin evidencia inventada:** cada afirmación técnica se apoya en el código, en `docs/` o en una fuente verificable. Se usan los estados de `EVIDENCE_MATRIX.md` (implementado, probado, verificado matemáticamente, validado experimentalmente) sin mezclarlos.
4. **Edición en paralelo:** antes de editar se vuelve a leer la sección; se avisa al otro qué sección se toma; un cambio inesperado se consulta antes de sobrescribirlo.
5. **Objetivos y metodología no se tocan por iniciativa propia:** una inconsistencia se presenta con evidencia y la deciden los autores, o el director cuando corresponda.

## Cómo se narra el desarrollo del software

El documento cuenta el desarrollo completo desde el día cero, no desde que empezó el apoyo con herramientas de IA.

- **Lo que muestra el repositorio:** el primer commit (2025-04-20) ya contenía 70 archivos y unas 12.700 líneas: los tres módulos, las interfaces de Qt Designer y el reporte PDF. El documento Word se creó el 2025-05-02. El apoyo con IA empezó en septiembre de 2026, sobre esa base ya avanzada.
- **Advertencia para las sesiones de IA:** la documentación de `docs/` empieza el 2026-09-07 y solo registra la etapa final: refinamiento de interfaz, reportes y decisiones D-016 a D-020. No describe el desarrollo anterior. Ninguna sesión debe concluir de `docs/` que el software empezó en esa fecha ni que ya estaba consolidado.
- **Qué deben contar las secciones 8.1 y 8.3, en orden:**
  - La preparación del entorno: PyCharm, Python, instalación de PySide6 y Qt Designer, e identificación de las librerías.
  - Las primeras interfaces en Qt Designer.
  - El modelo de cálculo (Sabine, Eyring y %ALCons).
  - La base de datos de las 23 aulas.
  - Los reportes PDF.
  - La integración en la arquitectura MVC.
  - La etapa final de refinamiento.
- **Lo que no está en el repositorio lo aportan los autores:** fechas de la etapa inicial, orden de las tareas, problemas encontrados y decisiones tomadas. Ninguna sesión lo completa con suposiciones.

## El repositorio y el trabajo con IA en el documento

Recomendación: citar el repositorio como entregable del software, apuntando a una versión limpia y fija, y no describir en la tesis el flujo interno de trabajo con asistentes.

- **Citar el repositorio:** sí. El documento ya dice en la metodología que el proyecto se subió a GitHub, y el código es el producto del trabajo de grado. Se cita en la Fase de Implementación Final (8.5) y en la Bibliografía, como programa de computador (NTC 1486, 18.3). Debe apuntar a una versión etiquetada (por ejemplo `v1.0`), no a la rama de trabajo.
- **Qué se cita del repositorio:** solo el código, el README, el manual de usuario y la documentación técnica del software. No se citan los documentos de coordinación interna (`CLAUDE.md`, `AI_RULES.md`, `docs/07_Trabajo_con_IA/`, `MANIFEST.json`).
- **Mención de la IA:** el documento no describe el proceso de trabajo con asistentes de IA ni lo presenta como eje del desarrollo, porque no lo fue. Solo se menciona donde sea pertinente y con su peso real: un recurso de apoyo en la etapa final. Puede ser una frase en la metodología, o una declaración breve si el director o la universidad la exigen (pendiente de confirmar). Nunca se afirma nada contrario a lo que ocurrió.
- **Limpieza del repositorio:** se hace en la Fase 6, cuando el software esté congelado. Borrar archivos no los quita del historial de Git: siguen visibles en los commits anteriores. Para que la versión citada se vea limpia hay dos opciones, que se deciden en esa fase:
  - Publicar un repositorio nuevo de entrega con solo el estado final.
  - Reescribir el historial del repositorio actual. Es destructivo y requiere autorización expresa de los dos autores.

## Fases del plan

El trabajo avanza en siete fases. Cada una termina en una puerta: un criterio que los dos aprueban antes de pasar a la siguiente. La reescritura (Fase 3) y la evidencia visual (Fase 4) avanzan al mismo tiempo, porque cada una la hace un autor distinto; las dos tienen que estar terminadas antes del formato final.

| Fase | Semanas (propuesta) | Puerta |
| --- | --- | --- |
| 0. Coordinación | Días 1–2 | Los dos con acceso de edición y el reparto aprobado |
| 1. Inventario de lo escrito | Semana 1 | Matriz de estado por sección aprobada |
| 2. Rediseño de la estructura | Semanas 1–2 | Índice final aprobado; decisiones abiertas llevadas al director |
| 3. Reescritura (en paralelo con la 4) | Semanas 2–4 | Contenido completo |
| 4. Evidencia visual (en paralelo con la 3) | Semanas 2–4 | Figuras al día y citadas |
| 5. Formato ICONTEC y validación final | Semana 5 | Lista de verificación NTC 1486 completa |
| 6. Limpieza y versión de entrega | Semana 5 | El documento cita la versión limpia del software |

1. **Fase 0 — Coordinación.** Ya hecho: el Google Doc creado, el protocolo de formato y el mensaje para Emanuel. Falta:
   - Darle a Emanuel permiso de edición con su correo.
   - Dejar el enlace público como Lector.
   - Aprobar este plan entre los dos.
2. **Fase 1 — Inventario de lo escrito.** Se recorre el Google Doc sección por sección y cada una se marca: conservar, corregir, reescribir, escribir nueva, mover o eliminar. Se parte de `CHAPTER_MAPPING.md` y se le suma lo detectado después: los títulos vacíos, las frases sobre validación y la bibliografía duplicada. Resultado: una matriz de estado por sección.
3. **Fase 2 — Rediseño de la estructura.** Se fija el índice final con capítulos y subcapítulos. También se decide:
   - Qué queda en el capítulo 7 (el método) y qué va en el capítulo 8 (los resultados), para no repetir.
   - Qué se lleva a anexos.
   - Las decisiones que necesitan al director (ver la última sección).
4. **Fase 3 — Reescritura.** Se hace en este orden:
   - Primero, las correcciones que cambian el sentido: validación, umbral de Peutz, Ayuda y Módulo 2.
   - Después, las secciones nuevas: 8.1, 8.3, 8.4 y 8.5.
   - Luego, Conclusiones (con la limitación del Objetivo 3) y Recomendaciones (validación experimental, usabilidad y una mención breve a la extensión móvil).
   - Por último, el Resumen.
   - Cada texto nuevo se muestra antes de insertarlo.
5. **Fase 4 — Evidencia visual.** Capturas nuevas desde una misma versión del software, diagramas rehechos y ejemplos de reportes PDF. El detalle está en la sección siguiente.
6. **Fase 5 — Formato ICONTEC y validación final.** Se exporta a Word y se aplica la lista de verificación de `PROTOCOLO_FORMATO_FINAL.md`: estilos, tabla de contenido, listas, numeración de tablas y figuras, ecuaciones, notas al pie y bibliografía.
7. **Fase 6 — Limpieza y versión de entrega.** Cuando el software esté congelado:
   - Se retiran los documentos de coordinación con IA (`CLAUDE.md`, `AI_RULES.md`, `MANIFEST.json`, `docs/07_Trabajo_con_IA/`) y las menciones a sesiones de IA dentro de `docs/`.
   - Se escriben el README y el manual de usuario.
   - Se crea una versión etiquetada, que es la que cita el documento.

## Capturas, diagramas y tablas por actualizar

De las 13 figuras actuales del documento, 11 hay que rehacerlas o volver a capturarlas, y faltan unas 5 capturas nuevas de pantallas que hoy no aparecen. En el documento las figuras no tienen número ("Figura ."); aquí se numeran por el orden en que aparecen.

**Figuras existentes**

| # | Figura (como aparece en el documento) | Acción | Por qué | Responsable |
| --- | --- | --- | --- | --- |
| 1 | Tablero Kanban para desarrollo del software | Conservar | Es evidencia real del proceso (confirmado por los autores) | — |
| 2 | Lógica interna del sistema desde el punto de vista teórico y funcional | Revisar y ajustar | Debe reflejar que el M3 reutiliza el motor del M1 y que existe la Ayuda | Emanuel (dibujo) · Daniel (revisión técnica) |
| 3 | Arquitectura de carpetas del software MVC | Rehacer | La estructura actual incluye `Recursos/estilos/`, `Datos/utils/` y `docs/` | Emanuel · Daniel |
| 4 | Diagrama de proceso general de la arquitectura MVC | Rehacer | Flujo actual formulario → controlador → modelo → resultados → PDF | Emanuel · Daniel |
| 5 | Flujo de actividades de prueba del software (3 imágenes) | Rehacer | Debe coincidir con la 8.4: prueba funcional y regresión, sin validación experimental | Emanuel · Daniel |
| 6 | Diagrama de componentes – Fase de Implementación Final | Rehacer | Componentes y dependencias reales | Emanuel · Daniel |
| 7 | Arquitectura MVC del Sistema (MVC+S) | Rehacer | Capas reales: Modelo, Vista, Controlador, Datos, Recursos | Emanuel · Daniel |
| 8 | Pantalla de inicio del software acústico | Nueva captura | Interfaz rediseñada (sep.–oct. 2026) | Daniel |
| 9 | Menú principal del sistema | Nueva captura | Interfaz rediseñada | Daniel |
| 10 | Formulario de análisis del tiempo de reverberación | Nueva captura | Interfaz rediseñada | Daniel |
| 11 | Ventana de ejemplo de aula 209 y 210 del Bloque H | Nueva captura | La Base de Datos ahora muestra tarjetas por superficie | Daniel |
| 12 | Ejemplo de resultados gráficos del análisis acústico | Nueva captura | Nuevo bloque de resultados: veredicto, Tr MID y tabla por banda | Daniel |
| 13 | Diagrama de flujo de navegación del software | Rehacer | Faltan la pantalla de resultados propia del M2 y la Ayuda V1 de 6 secciones | Emanuel · Daniel |

**Capturas nuevas que faltan**

- Formulario del Módulo 2 (Inteligibilidad) y su pantalla de resultados con la escala de 6 niveles.
- Menú de la Ayuda V1.
- Reporte PDF de tiempo de reverberación (una o dos páginas representativas).
- Reporte PDF de inteligibilidad.
- Validación en línea de un formulario (opcional).

**Tablas por corregir**

- Tabla 1 (Requisitos funcionales): revisarla contra las pantallas actuales.
- Tabla 2 (ficha del módulo de Tiempo de Reverberación): el módulo activo es `Modelo/calculoRT2.py`, no `calculoRT.py`.
- Tabla 3 (ficha del módulo de Inteligibilidad): el módulo activo es `Modelo/alcons2.py` (clase `AlconsCalculator`); falta la categoría "Crítico"; el umbral es 3,16 × Dc.
- Tablas 2 y 3, criterios de aceptación: mencionan errores frente a mediciones experimentales que no se hicieron.
- Tabla 5 (ficha del Reporte PDF): la ubicación real es `Datos/utils/reportePDF.py`.

Regla para las capturas: tomarlas todas de una misma versión del software (un commit fijo), con la misma resolución (1920×1080) y con el mismo salón de ejemplo, para que se vean coherentes entre sí.

## División de tareas

Daniel se encarga de todo lo que depende del software y del repositorio: capturas, evidencia técnica y los capítulos de implementación y prueba. Emanuel se encarga de la revisión del texto existente, los diagramas, la bibliografía y la teoría. Las conclusiones se escriben entre los dos.

Entornos de trabajo:

- **Daniel:** Claude Code sobre el repositorio (código, capturas, `docs/`) y su sesión de Claude conectada al Google Doc.
- **Emanuel:** su sesión de Claude conectada al Google Doc y al repositorio en modo lectura.

| Fase | Daniel | Emanuel | Juntos |
| --- | --- | --- | --- |
| 0. Coordinación | Compartir el Google Doc con permiso de edición; enviar este plan | Confirmar acceso de edición desde su sesión de Claude | Aprobar este plan y el reparto |
| 1. Inventario | Revisar 8.2 y las fichas técnicas contra el software real | Revisar capítulos 1 a 7 y la bibliografía con `CHAPTER_MAPPING.md` | Aprobar la matriz de estado por sección |
| 2. Rediseño de estructura | Proponer el contenido de 8.1 a 8.5 y de los anexos técnicos | Proponer Resumen, Glosario, Conclusiones y Recomendaciones | Aprobar el índice final; llevar las decisiones pendientes al director |
| 3. Reescritura | Escribir 8.1, 8.3, 8.4 y 8.5 | Hacer las correcciones puntuales de los capítulos 1, 6, 7 y 8.2; depurar la bibliografía y las notas al pie; escribir el Glosario | Conclusiones, Recomendaciones y Resumen |
| 4. Evidencia visual | Tomar todas las capturas; validar técnicamente cada diagrama | Rehacer los diagramas 2 a 7 y 13 | Revisar juntos que cada figura esté citada en el texto |
| 5. Formato ICONTEC | Exportar a Word; rehacer ecuaciones y fichas técnicas | Aplicar estilos, tabla de contenido, listas de tablas y figuras, y bibliografía | Revisar la lista de verificación final completa |
| 6. Limpieza y versión de entrega | Limpiar el repositorio, escribir el README y el manual, crear la versión etiquetada | Verificar que el enlace citado en el documento lleve a la versión limpia | Decidir entre un repositorio nuevo o reescribir el historial |

Regla de propiedad: cada sección del Google Doc tiene un solo dueño a la vez. Para tocar una sección del otro, se le avisa antes o se deja un comentario en el documento.

## Cronograma propuesto

La propuesta cubre unas 6 semanas, contadas desde que los dos aprueben el plan; la semana 6 queda como margen para la revisión del director. Las fechas reales se fijan cuando se conozca la fecha de sustentación.

1. **Fase 0 — Coordinación:** los primeros 1 o 2 días.
2. **Fase 1 — Inventario:** semana 1.
3. **Fase 2 — Rediseño de estructura:** final de la semana 1 y comienzo de la semana 2.
4. **Fases 3 y 4 — Reescritura y evidencia visual, en paralelo:** semanas 2 a 4.
5. **Fase 5 — Formato ICONTEC y validación final:** semana 5.
6. **Fase 6 — Limpieza del repositorio y versión de entrega:** semana 5, cuando el software esté congelado.
7. **Margen y revisión del director:** semana 6.

Dato que falta para fijar fechas: la fecha de sustentación y la fecha límite de entrega del documento al programa.

## Decisiones pendientes e inconsistencias detectadas

Hay 8 decisiones abiertas y un dato que solo pueden aportar los autores; todo debe resolverse antes de la Fase 3 o durante ella. Ninguna se resuelve por iniciativa de una sesión de IA.

**Decisiones de los autores o del director**

| # | Decisión | Quién decide | Bloquea |
| --- | --- | --- | --- |
| 1 | Fecha de sustentación y fecha límite de entrega del documento | Autores y programa | El cronograma |
| 2 | Si se debe declarar el uso de herramientas de IA en el documento | Director y normativa de la universidad | 8.5 y Fase 6 |
| 3 | Cómo reportar "verificado matemáticamente": hacer primero casos de referencia contra las fórmulas, o usar un término más débil | Autores | 8.4 y Conclusiones |
| 4 | El Objetivo 4 pide personalizar modelos de cálculo y formatos de salida, pero el software calcula siempre Sabine y Eyring y solo exporta PDF | Director (el objetivo no se reformula por cuenta propia) | Conclusiones |
| 5 | Aval del director para D-019 (6 categorías de %ALCons) y D-020 (umbral 3,16 × Dc) | Director | 6.1.3, Tabla 3 y Conclusiones |
| 6 | Si se empaqueta un ejecutable para hacer la evaluación de usabilidad o si queda como trabajo futuro | Autores | 8.4 y Recomendaciones |
| 7 | Duración real del desarrollo (el capítulo 7.2 dice "tres meses") | Autores | Capítulo 7 y 8.3 |
| 8 | Qué se lleva a anexos: capturas, los 23 resultados calculados, decisiones D-011 a D-020 | Autores | Índice final |

**Dato que solo pueden aportar los autores:** la historia de la etapa inicial, desde la instalación del entorno hasta agosto de 2026. Incluye fechas aproximadas, orden de las tareas, dificultades y decisiones. Sin ese dato no se pueden escribir 8.1 ni 8.3.

**Inconsistencias ya identificadas en el documento**

1. Umbral de Peutz: el párrafo de 6.1.3 dice "3,5 veces"; la ecuación (4) ya dice 3,16 × Dc. Además, la ecuación (4) se dañó al convertir a Google Docs.
2. Frases que hablan de validación experimental, que no se hizo:
   - Introducción: "La validación del software se llevará a cabo...", "modelos matemáticos validados" y "resultados precisos".
   - 7.1: "validación del software mediante mediciones reales".
   - I.D.E.A.L.: "producto funcional, validado y completo".
   - Fase de Prueba: "Validación con salones reales del bloque H".
   - Introducción del capítulo 8: "mediciones experimentales".
   - Criterios de aceptación de las Tablas 2 y 3.
3. Bibliografía duplicada: Rodríguez y Jimeno aparece 3 veces (una con el DOI del artículo de Durán Uron); Guerra García, Fernández Maldonado y Pacheco Molina aparecen 2 veces cada uno.
4. La NTC 4595 aparece con dos títulos distintos, y la frase "introduce las fórmulas de Sabine y Eyring" no está verificada.
5. Datos técnicos desactualizados: "pyuic6" en lugar de `pyside6-uic`, y Python 3.9 en lugar de 3.13.
6. Portada con año 2025 y página de presentación con año 2020.
7. La descripción de la Ayuda (manual, créditos, contacto) no coincide con la Ayuda V1 de 6 secciones.
8. El Módulo 2 se describe como "un cuadro de texto informativo"; hoy tiene una pantalla de resultados propia.
9. Riesgo de repetir contenido: el capítulo 7.2.3 ya describe las actividades de cada fase, y el capítulo 8 debe presentar sus resultados sin repetirlas.
10. Faltan números en las figuras ("Figura .") y hay referencias rotas ("Error: Reference source not found"). Se corrigen en la Fase 5.
