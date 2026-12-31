# Changelog

## 2026-12-31 (3) — Íconos Lucide y revisión de coherencia documento–software (sin cambios de código)

- Agregados 36 íconos Lucide v1.98.0 (ISC) en `Recursos/iconos/lucide/` (SVG, PNG 64 px, licencia y mapa), más los interruptores propios `switch-on/off`. El prototipo usa los mismos trazos. Créditos actualizados.
- Revisión de coherencia: las ecuaciones (1)–(9) del Google Doc maestro coinciden con el motor del prototipo y con D-022: Dc = 0,14·√(Q·R) y umbral 3,16·Dc. La incoherencia («3,5 veces» y «0.14QR» sin raíz) solo existe en la copia antigua `proyectoGradoSoftware.docx` del Proyecto de claude.ai, no en el documento maestro.
- La ayuda del prototipo numera las fórmulas como Ec. (1)–(9), igual que la tesis.
- Prototipo: incorporado el ejemplo «cumple / no cumple» de las tarjetas, editado desde la página del artefacto.

## 2026-12-31 (2) — Prototipo v3: portada, menú plegable y ayuda ampliada (sin cambios de código)

- Portada con marca «Room Acoustic», subtítulo más pequeño, ecualizador animado y pie institucional. Una sola acción principal («Comenzar»); el enlace secundario abre Ayuda › Guía rápida.
- Menú lateral cerrado por defecto (solo íconos con tooltip) y botón para abrirlo.
- Módulo 1: secciones sin recuadros, separadas por líneas; un solo panel de resumen. Se quitó el índice de secciones (el resaltado fallaba en «Opciones»); la lista «Progreso» lleva a cada sección.
- Se quitaron los botones «Volver» del pie cuando la cabecera ya tiene el botón atrás.
- Ayuda: guía rápida en línea de tiempo con miniaturas; fórmulas con variables y ejemplos calculados (Módulos 1 y 2); «Cómo leer los resultados» con gráfica anotada; «El reporte PDF» con páginas de ejemplo anotadas; glosario de 19 términos basado en el marco conceptual del documento; 12 preguntas frecuentes; créditos con tecnologías y licencias, datos, modelos y normas.
- POR VALIDAR: origen y licencia de los íconos (no documentado en RESOURCES.md); fotos del equipo pendientes.

## 2026-12-31 — Prototipo v2: sistema de diseño unificado (sin cambios de código)

- Riel de navegación lateral, cabecera con migas y pie de acciones iguales en todas las pantallas. Tokens únicos de color, espaciado, radio y tipografía.
- Inicio con el bloque centrado; tarjetas de módulos centradas y de la misma altura.
- Módulo 1: cuatro secciones con estado (Dimensiones, Superficies, Mobiliario, Opciones), panel fijo con plano del aula, datos calculados y verificación. Campos numéricos con flechas integradas y el mismo ancho; tooltips en cada dato.
- Mobiliario y objetos: toda la base de materiales (como `obtener_lista_materiales()`), por unidad o por m², límite 10 y botones rápidos.
- Opciones del análisis (objetivo específico 4): nombre del aula, ocupación, métodos visibles y contenido del PDF.
- Módulo 2: botón «Usar datos del Módulo 1» y acordeón con las fórmulas.
- Módulo 3: plano del aula y condiciones fijas (50 %, distancia registrada, Q = 2); ya no se editan.
- Resultados: 4 tarjetas de igual altura, gráfica con las cuatro series (vacía continua, media ocupación punteada) y series que se ocultan.
- PDF: gráfica y tabla con ambas condiciones, recomendaciones y opciones de contenido.
- Ayuda: centro de ayuda con barra lateral, buscador y 13 secciones.
- Mapa Qt: 195 controles, 49 nuevos.
- POR VALIDAR: revisión visual del usuario.

## 2026-12-24 (13) — Prototipo HTML navegable de la interfaz mejorada (sin cambios de código)

- Nuevo `docs/04_Interfaz_y_Recursos/prototipo/`: `index.html` (generado), `template.html`, `engine.js`, `data.json`, `icons.json`, `build.py` (`python3 build.py` regenera `index.html`; rutas en `/tmp/ra/proto/`, ajustar si se ejecuta desde el repo).
- Pantallas: Inicio, selección de módulos, Módulo 1 (con ocupación NTC y coeficiente medio calculado), Módulo 2, Módulo 3 (23 tipos corregidos y base v3), resultados RT (vacía/media ocupación, veredicto NTC y BB93, %ALCons), resultados IH, Ayuda (8 secciones, tabla de 53 materiales) y reporte PDF de 4 páginas.
- `engine.js` verificado contra `modelo_materiales_propuesto.csv` (23 tipos, 50 %): diferencia máxima 0,005 (redondeo).
- Modo «Mapa Qt»: cada control indica clase PySide6, objectName (existente o NUEVO), archivo `.ui` y helper QSS. Es la guía para portar la interfaz.
- POR VALIDAR: revisión visual del usuario; nada de esto toca el software todavía.

## 2026-12-24 (12) — D-023 aprobada y base del PTB guardada como anexo (sin cambios de código)

- DECISIONS.md: D-023 (base de materiales v3 y condición de evaluación por
  norma), aprobada por Daniel.
- Nuevo `docs/02_Modelo_Acustico_y_Datos/fuentes/PTB_abstab_wf.xls`.

## 2026-12-24 (11) — Contraste con la base del PTB y resultados por norma (sin cambios de código)

- Base v3 contrastada con el PTB: 53 materiales, 13 fuentes, 1199 fórmulas;
  vidrio, yeso sobre metal desplegado, ladrillo sin pintar, revoque rugoso,
  parquet sobre asfalto y otros actualizados; puerta metálica agregada.
- `VALIDACION_COEFICIENTES.md` sección 9: validez del PTB, homologación de
  la NTC a universidades, criterio por norma y resultados oficiales
  propuestos de los 23 tipos.

## 2026-12-24 (10) — Límite α ≤ 1 y nombres sin marca en la base v3 (sin cambios de código)

- Hoja Propuesta: MIN(1; …); placa de yeso, espumas (tipo A/B) y lanas de
  vidrio sin marca. Explicación del criterio de ocupación y prueba de
  robustez en `VALIDACION_COEFICIENTES.md` 8.7.

## 2026-12-24 (9) — Base de materiales v3 completa y criterio de ocupación (sin cambios de código)

- `Base_materiales_propuesta.xlsx` v3: 52 materiales (39 revisados + 13
  nuevos), 12 fuentes catalogadas (incluye NTC 4595:2025 y Fiberglass
  Colombia), estado y acción por material.
- Hallazgo: la NTC 4595:2025 (8.4.8) exige el TR con media ocupación.
  `modelo_materiales_propuesto.py` agrega la variante M.
- `VALIDACION_COEFICIENTES.md` sección 8 (supera 6 y 7).

## 2026-12-24 (8) — Base de materiales propuesta v2 (sin cambios de código)

- Nuevo `Base_materiales_propuesta.xlsx` y `construir_base_materiales.py`:
  9 fuentes catalogadas, valores por fuente y propuesta por mediana.
- `modelo_materiales_propuesto.py` lee la base propuesta; variantes P/I/S.
- `VALIDACION_COEFICIENTES.md` sección 7 (supera la sección 6).

## 2026-12-24 (7) — Tabla de materiales con fuentes y modelo propuesto (sin cambios de código)

- `VALIDACION_COEFICIENTES.md` sección 6: materiales descritos según fotos,
  coeficientes citados (Carrión 1998, compilación pyroomacoustics, ensayo
  ISO 354, guía ASA), dos variantes de mobiliario, resultados de los 23
  tipos y tabla de diferencias con el estudio de 2020.
- Nuevo `modelo_materiales_propuesto.py` y su CSV.
- HANDOFF: pendiente de software consolidado (no implementado).

## 2026-12-24 (6) — Estudio fotográfico del Bloque H (sin cambios de código)

- Nuevo `ESTUDIO_FOTOGRAFICO_2020.md`, `escenario_fotos_2020.py` y su CSV:
  sillas reales (pupitres de plástico), errores de ventanas en `salones.py`,
  piso de baldosa, puertas con rejilla; escenario de los 23 tipos.

## 2026-12-24 (5) — Validación de coeficientes contra fuentes (sin cambios de código)

- Nuevo `docs/02_Modelo_Acustico_y_Datos/VALIDACION_COEFICIENTES.md`: 10
  materiales comparados con Carrión (1998), base de pyroomacoustics y un
  ensayo ISO 354 de sillas; sensibilidad de los 23 tipos al tipo de silla.
- `CONTRASTE_ESTUDIO_2020.md`: aclarado que las dimensiones del estudio sí
  se midieron en sitio; el TR fue calculado.

## 2026-12-24 (4) — Contraste con el estudio de 2020 (sin cambios de código)

- Nuevo `docs/05_Calidad_y_Validacion/verificacion/CONTRASTE_ESTUDIO_2020.md`
  con la tabla de los 23 tipos: error de Dc en el estudio, ᾱ incoherente con
  su TR, diferencias de datos de entrada y sensibilidad a las sillas.

## 2026-12-24 (3) — Decisiones: material del tipo 17, coeficiente medio y criterio de usabilidad (sin cambios de código)

- Tipo 17 (aula 411): el estudio base solo da 20 sillas, sin material; se
  adopta `Butaca bien tapizada` como en los otros 22 tipos (HANDOFF punto 2).
  Aplicado ya en la hoja de referencia (5060 fórmulas, 0 errores): Tr MID
  Sabine 1,49 s, %ALCons 2,74 %.
- Coeficiente medio: en M1 y M3 pasa a dato calculado ᾱ = A(2000)/S, de solo
  lectura; en M2 sigue como entrada (HANDOFF punto 5, con el efecto en R y Dc).
- Prueba de usabilidad: criterio aprobado (4 de 5 por tarea y SUS ≥ 68);
  registro a migrar a Formulario de Google.

## 2026-12-24 (2) — Capítulo 8: correcciones, hoja de referencia y prueba de usabilidad (sin cambios de código)

- Google Doc (sesión de Daniel): espacio en «de la NTC», sin cursiva; «Elección
  del usuario»; Tabla 21 con ᾱ fijo entre 0,20 y 0,25 por tipo; Anexo A remite a
  8.2.2.4; aula 501 del tipo 18 en la Tabla 23 y en el Anexo B; Python 3.13 en
  bibliografía y nota 9; nota 8 (Wikipedia) reemplazada por Bistafa y Bradley y
  nota 69 a Op. cit.; «nrono.» corregido y URL en la entrada de Bistafa; cita del
  repositorio unificada (nota 112); entradas de LinkedIn y Wikipedia retiradas de
  la bibliografía. Las erratas se editaron directamente (el documento estaba en
  modo edición); las notas y la bibliografía quedaron como sugerencias.
- Nueva `docs/05_Calidad_y_Validacion/verificacion/Hoja_referencia_23_tipos.xlsx`
  (y su generador): cálculo independiente con el modelo corregido; coincide con
  Python (≤ 0,005) y con el software actual en los 17 tipos sin error de
  materiales.
- Nueva `docs/05_Calidad_y_Validacion/usabilidad/`: protocolo de la prueba (5
  participantes, 3 tareas, SUS) y registro en Excel con el cálculo del SUS.
- `HANDOFF.md`: cambios de código pendientes para cerrar el capítulo 8 (8 puntos).

## 2026-12-24 — Auditoría de sugerencias y traspaso del documento (sin cambios de código)

- Nueva carpeta `docs/08_Alineacion_Academica/auditoria/` con el informe y el Excel de la auditoría de sugerencias, actualizados con los cambios del 22 y 23 de diciembre: reestructuración del capítulo 8 y formato NTC 1486:2022 de leyendas, fuentes y espaciado, todo en modo sugerencia.
- `HANDOFF_DANIEL.md` resume reglas, estado y pendientes para retomar el trabajo desde otra cuenta.

## 2026-12-20 — Figura 3 sin marca de agua sustituida como sugerencia

- En Google Docs, la imagen original queda marcada para eliminar y la versión limpia (`figuras/F-C7-03_kanban_limpia.png`) se inserta con el mismo ancho (17,59 cm), en una sola sugerencia (`suggest.hwob189i52uu`). Sugerencias: 156. Detalle en `INVENTARIO_SUGERENCIAS_CAP7.md` §10.6.

## 2026-12-19 (3) — Ronda final de correcciones del capítulo 7 (sin cambios de código)

- Correcciones de la auditoría aplicadas en Google Docs como sugerencias: tablero Kanban según la evidencia, D-022 sin implementar en 7.4.1, origen de ᾱ por módulo, TR de Sabine en 2000 Hz para el %ALCons, PR #32 abierto, OE3 y OE4 parciales con asterisco, MVC+S, formato de Op. cit., páginas (Oberkampf p. 14, Hunt p. 27), Frascati p. 53-54 con entrada nueva en la bibliografía, títulos de tercer nivel en mayúscula inicial y repeticiones eliminadas.
- Sugerencias: 131 → 155, sin eliminar ninguna anterior. Capítulos protegidos, notas al pie ajenas y objetivos sin cambios.
- Figura 3: versión sin marca de agua preparada (`figuras/F-C7-03_kanban_limpia.png`); se conserva el original y la sustitución está pendiente de aprobación.
- Pendientes: la sugerencia `dg54o78q8pec` no se rechazó (incluye texto); las tablas partidas se ajustarán después de aceptar; incidencias T2, T3, T4 y T6. Detalle en `INVENTARIO_SUGERENCIAS_CAP7.md` §10.

## 2026-12-19 (2) — Tabla 2 (R y Dc), nota D-022 y figuras verticales (sin cambios de código)

- Capítulo 7 en Google Docs, como sugerencias:
  - Filas de R (ecuación 6) y Dc (ecuación 7) en la Tabla 2.
  - Nota que distingue la implementación vigente de D-022 (por implementar).
  - Figura 5 a 15 cm.
  - Figuras 1 y 2 reemplazadas por versiones verticales.
- Nuevos archivos: `docs/08_Alineacion_Academica/figuras/F-C7-01v_*` y `F-C7-02v_*` (.dot, .png y .svg). Los originales se conservan.
- Detalle y verificación en `INVENTARIO_SUGERENCIAS_CAP7.md` §9.2. D-022 sigue sin implementar.

## 2026-12-19 — Lote B del capítulo 7 como sugerencias (sin cambios de código)

- Google Doc: Figuras 1, 2 y 5, estilo del cuerpo de 7.2, leyendas y fila
  de regresión de la Tabla 5, en modo «Sugerencias». Filas R y Dc de la
  Tabla 2 pendientes de decisión (ver `INVENTARIO_SUGERENCIAS_CAP7.md`, 9).

## 2026-12-18 (2) — Capítulo 7 aplicado como sugerencias (sin cambios de código)

- Google Doc: lote A v2 del capítulo 7 aplicado en modo «Sugerencias»
  desde Chrome (78 intervenciones = 124 operaciones) y tres cambios de
  notas al pie del lote B. Verificación por API en
  `INVENTARIO_SUGERENCIAS_CAP7.md` (apartado 8).
- Pendientes: imágenes de las Figuras 1, 2 y 5, estilo del cuerpo de 7.2,
  filas nuevas de las Tablas 2 y 5.

## 2026-12-18 — Revisión integral del capítulo 7 (sin cambios de código)

- Nuevo `docs/08_Alineacion_Academica/CAPITULO_7_REVISION.md`: diagnóstico,
  texto propuesto, referencias verificadas y pendientes del capítulo 7.
- Figuras nuevas del capítulo 7 en Graphviz (`figuras/F-C7-01`, `F-C7-02`,
  `F-C7-05`, con PNG y SVG).
- Google Doc sin cambios: la escritura por API fue rechazada por falta de
  permiso de edición de la cuenta conectada.
- `HANDOFF.md`, `CHAPTER_MAPPING.md` y la bitácora de la sesión académica
  actualizados.

## 2026-12-14 (3) — Revisión del capítulo 8 (sin cambios de código)

- Google Doc: sugerencias de Daniel sobre el capítulo 8 de Emanuel (títulos,
  títulos de figuras, referencia a la NTC, nota del capítulo 7, bibliografía).
- Nuevo `PROMPT_REVISION_FORMATO_CAP8.md` con las tareas de diseño ICONTEC
  para la sesión de Emanuel; `HANDOFF.md` actualizado.

## 2026-12-14 (2) — Capítulo 7 aceptado en el documento (sin cambios de código)

- Google Doc: se aceptaron las sugerencias del capítulo 7. Los títulos
  7.4.3.1–7.4.3.5 se rehicieron para conservar el numeral (NTC 1486 exige
  numeración hasta el 4.º nivel) y se quitó "Actividades realizadas:".
- Quedan sin aceptar, por decisión del equipo: objetivo específico 3,
  4.1/4.2 e Introducción.
- `HANDOFF.md`: estado del capítulo, método para editar títulos numerados
  y formato menor pendiente. `CHAPTER_MAPPING.md` §7 actualizado.

## 2026-12-14 — Plan de pruebas y pendientes de la Metodología (sin cambios de código)

- Nuevo `docs/05_Calidad_y_Validacion/PLAN_DE_PRUEBAS.md`: pruebas
  unitarias con unittest y casos calculados a mano, pruebas de datos,
  verificación contra hoja de referencia, integración y usabilidad
  (5 usuarios).
- `HANDOFF.md`: pendientes del capítulo 7 (manual de usuario en Ayuda, sin
  video demo; figuras por elaborar; traslados al capítulo 8; fechas).

## 2026-12-07 (3) — Materiales sin coeficiente y tabla de absorción (sin cambios de código)

- `HANDOFF.md`: error verificado: materiales que no existen en
  `coefs_absorcion.xlsx` suman absorción 0 sin aviso (`Hormigón Normal` en
  los tipos 8, 9, 14, 15 y 16; `Escritorios de madera y metal` en el tipo
  17, que explica su TR de 2,74 s). Instrucciones de corrección, validación
  y prueba.
- `HANDOFF.md`: origen de `coeficientes.xlsx` (compilación FADU, Uruguay;
  no es fuente primaria), ampliación de la tabla, objetos por unidad
  (m² por objeto) y tipo de silla del Bloque H (POR VALIDAR).

## 2026-12-07 (2) — D-022 aprobada y análisis del estudio base (sin cambios de código)

- `DECISIONS.md`: D-022 pasa a APROBADA (Opción A; ᾱ = A(2000)/S_total),
  pendiente de implementación.
- `HANDOFF.md`: instrucciones definitivas para corregir Dc y ᾱ; análisis del
  estudio base de 2020 (error de Dc = 0,14·√(Q/R), %ALCons corregido
  3,43 %–9,46 %, inconsistencias de R, ᾱ, S_total y Eyring del tipo 13);
  lista de validación de datos de entrada (fuente de coeficientes, tipo de
  silla, semántica por unidad, "Butaca de madera" ausente, tipo 17).

## 2026-12-07 — Documentación: inconsistencias de Dc y ᾱ (D-022, sin cambios de código)

- `DECISIONS.md`: nueva D-022 (POR VALIDAR) sobre la distancia crítica de
  Peutz (0,21·√(V/TR) es la distancia límite; el factor 3,16 se aplica dos
  veces) y el ᾱ fijo usado en R.
- `ACOUSTIC_MODEL.md`: nota de inconsistencia en §4.2 y fuente primaria
  verificada (Carrión, 1998, p. 61, 68 y 69) en §6.
- `HANDOFF.md`: pendientes para Claude Code (D-022, ᾱ de R, diferencias con
  el estudio base de 2020, coherencia con Metodología).
- Verificación: script de comparación sobre los 23 salones (r = 1,5 m): los
  %ALCons son idénticos con ambas formulaciones de Dc.

## 2026-12-04 — D-021: criterios de referencia del Tr MID (NTC 4595:2025 + BB93)

- Nuevo `Modelo/criteriosRT.py`: `tr_mid`, `limite_ntc4595`, `evaluar_criterios`
  y textos de apoyo. No calcula RT; compara el Tr MID ya calculado.
- `Modelo/calculoRT2.py`: `calcular_resultados()` añade `volumen` y
  `criterios_rt`; `graficar_rt60()` recibe `volumen` (opcional) y dibuja la
  línea NTC (verde, continua) y la línea BB93 (roja, punteada) rotuladas.
- `Vista/ventGraficaRT.py`: veredicto "DENTRO / FUERA DEL CRITERIO" según el
  criterio principal, línea con los dos criterios y su resultado, tooltip y
  conclusión nuevos (sin "cumple la norma").
- `Datos/utils/reportePDF.py` (página 3): tarjetas con los dos límites, tabla
  "Comparación con los Criterios de Referencia", semáforo con el criterio
  principal, textos de interpretación y conclusión; texto de la gráfica en
  la página 2. `_semaforo` acepta un texto opcional (compatible).
- `Vista/ventInteligibilidad.py`: la guía del campo TR decía "Optimo para
  aulas: 0.4 – 0.8 s" (sin fuente); ahora muestra los criterios de referencia
  (por código, sin regenerar el `.ui`, D-011).
- `Vista/ventAyuda.py`: la página de RT añade "Criterios de referencia".
- Nueva prueba automatizada `tests/test_criterios_rt.py` (8 casos: umbrales
  inclusivos de la Tabla 21, regla Sabine + Eyring, recinto > 566 m³, valores
  "Infinito"). Ejecutar: `python -m unittest tests.test_criterios_rt`.
- **Verificación**: `sabine_rt`, `eyring_rt` y reporte de %ALCons idénticos en
  los 23 salones frente a `master`; capturas offscreen de resultados (tipo 1,
  tipo 5 y un recinto de 720 m³), Ayuda e Inteligibilidad; PDF de los tres
  casos (4 páginas, sin desbordes); arranque real de `main.py` sin errores.

## 2026-10-11 — D-017 implementada: feedback al guardar el PDF de RT

`Datos/utils/reportePDF.py::ReportePDF.reporte_tiempo_reverberacion` (usada
por M1 y M3, vía `VentanaGraficaRT`) no informaba éxito ni error al guardar
el PDF, a diferencia de `reporte_inteligibiliad` (M2), que sí lo hacía. Se
cierra la brecha señalada en D-017 (`docs/06_Historial_y_Decisiones/DECISIONS.md`).

- El cuerpo del método se envolvió en `try/except Exception`, con el mismo
  patrón que ya usaba `reporte_inteligibiliad`: `QMessageBox.Information`
  ("Reporte Generado", con la ruta del archivo) si el guardado tiene éxito,
  `QMessageBox.Critical` ("Error", con el mensaje de la excepción) si falla.
  No se cambió la firma del método (la propuesta original de D-017
  consideraba necesario cambiarla; no lo fue).
- No se tocó la lógica de dibujo del PDF (`_dibujar_reporte_rt`, `_Doc`,
  encabezado, pie, paginación) ni ningún otro método de `ReportePDF`. No se
  modificó M1, M2 ni M3 (solo el guardado del PDF compartido por M1/M3).
- Cancelar el diálogo de guardado sigue sin mostrar ningún mensaje ni crear
  archivo (comportamiento ya existente, verificado sin cambios).
- **Pruebas**: script con `QFileDialog.getSaveFileName` y `QMessageBox.exec`
  simulados (mismo criterio que `docs/05_Calidad_y_Validacion/TESTING.md` §8), contra un resultado
  real de `calcular_resultados` (Salón tipo 1): (a) guardado exitoso →
  PDF con cabecera `%PDF-` y `QMessageBox.Information` con la ruta correcta;
  (b) ruta en directorio inexistente → no crea archivo, `QMessageBox.Critical`
  con el mensaje de la excepción; (c) cancelar → sin archivo, sin mensaje.
  Los tres casos pasaron.

## 2026-10-11 — Módulo 2 (Inteligibilidad): pantalla de resultados propia y cierre visual (bloque M2-UX)

Auditoría UX/UI previa sin cambios de código; este bloque implementa lo
aprobado de esa auditoría. No se tocó `Modelo/alcons2.py`,
`Datos/utils/reportePDF.py`, ni ningún `.ui`/`.py` generado (mismo criterio
D-011). D-019 (clasificación de %ALCons) no se modificó.

- **Nueva pantalla de resultados** (`Vista/ventResultadosInteligibilidad.py`,
  clase `VentanaResultadosInteligibilidad`): reemplaza el `QMessageBox` que
  mostraba antes `mostrar_resumen_reporte`. Construida en Python puro, sin
  `.ui` nuevo (mismo criterio que `VentanaGraficaRT`): valor de %ALCons y
  categoría en grande con el color del nivel, escala de 6 segmentos (colores
  y umbrales tomados directamente de `Datos/utils/reportePDF.py::NIVELES_ALCONS`
  y `_nivel_alcons`, para que esta pantalla y el PDF no puedan desincronizarse),
  parámetros utilizados y resultado acústico (Dc, R). Reutiliza
  `estiloBarraSuperior`/`estiloBotonAtras`/`estiloBarraInferior`/
  `estiloTarjeta`/`estiloTexto` de `Recursos/estilos/estilo.py`, sin estilos
  paralelos. El PDF se genera llamando a `ReportePDF.reporte_inteligibiliad`
  directamente, sin duplicar lógica.
- **`Vista/ventInteligibilidad.py`**:
  - Flechas de los 5 `QDoubleSpinBox` (`distanciaRyE`, `recintoTR`,
    `volumenSala`, `coeficienteMedio`, `superficieTotal`): no tenían QSS de
    `::up-button/::down-button/::up-arrow/::down-arrow`, así que Qt usaba el
    control nativo, invisible sobre el fondo oscuro. Se aplica el mismo
    bloque QSS (y los mismos iconos `angulo-arriba.png`/`angulo-abajo.png`)
    que ya corrige esto en `Vista/ventTiempoReverberacion.py`.
  - Validación: el `QMessageBox.Warning` bloqueante se reemplaza por un
    texto inline (`labelErrorInteligibilidad`, nuevo `QLabel`, no viene del
    `.ui`) con el mismo prefijo `⚠` y el mismo criterio no bloqueante que el
    formulario de RT; el mensaje ahora nombra cada campo inválido en vez de
    un texto genérico. De paso se corrige el tope superior del coeficiente
    de absorción (antes solo exigía `> 0`; ahora `0 < α ≤ 1`, coherente con
    `docs/03_Modulos_y_Requisitos/REQUIREMENTS.md`) — una corrección que la auditoría anterior daba
    por hecha pero no estaba implementada.
  - Cabecera y pie: reemplazados los estilos inline por los helpers
    centralizados (`estiloBarraSuperior`, `estiloBotonAtras`,
    `estiloBarraInferior`), igual que el resto de la app.
  - `botonGoHome` ya no lleva icono de chevron (inconsistente con Módulo 1 y
    Base de Datos, que lo dejan solo texto).
  - `enviar_calculos_inteligibilidad` navega ahora a
    `VentanaResultadosInteligibilidad` (mismo patrón que
    `abrir_ventana_tiempoReverberacion`/`iniciar_analisis`: `addWidget` +
    `setCurrentWidget`, `indice_anterior` guardado antes de navegar).
  - `mostrar_resumen_reporte`, `generar_reporte_pdf` y `agregar_marca_agua`
    quedan sin uso (superados por la pantalla nueva); se conservan
    documentadas, sin eliminar, mismo criterio que `_marca_agua` (UX-07).
- **Iconos**: no se incorporó ningún icono nuevo de los 9 agregados por el
  equipo en `Recursos/iconos/` (`advertencia.png`, `distanciaPeople.png`,
  `info.png`, etc.) — se reutilizaron solo los ya existentes
  (`terapia-musical.png`, `angulo-izquierdo.png`, `angulo-arriba.png`,
  `angulo-abajo.png`). La auditoría UX/UI propuso `distanciaPeople.png`
  (junto a "Distancia (r)" en la guía) e `info.png` (junto a "Guía de
  valores") como mejoras opcionales de bajo costo; no se implementaron en
  este bloque porque exigirían reestructurar `frame_GuiaValores` (más
  invasivo que lo demás de este bloque) — quedan documentadas en
  `docs/04_Interfaz_y_Recursos/RESOURCES.md` para un bloque de pulido visual posterior.
- **Pruebas**: validación (todos los campos en 0, coeficiente > 1, caso
  válido); navegación completa a través de la app real
  (`VentanaPrincipal` → Iniciar análisis → Inteligibilidad → Resultados →
  Atrás/Ir al Inicio); los 6 niveles de %ALCons renderizan con su color
  correcto en la nueva pantalla; capturas en 500×800, 1366×768 y 1920×1080;
  sin advertencias de Qt nuevas; PDF generado desde la nueva pantalla; 23
  salones, Sabine/Eyring y %ALCons numérico sin cambios.
- **No incluido a propósito**: responsividad de las 3 columnas del
  formulario (`frame_GuiaValores`/`frame_form`/`frame_escala`) en ventanas
  muy angostas — no se modificó (el `.ui` no se tocó) y no se pudo medir con
  certeza fuera de una pantalla real; queda señalado para revisión.
  Tampoco: rediseño de Módulo 1 o 3, D-016, D-017, limpieza de legacy.

## 2026-10-11 — D-019 implementada: nueva clasificación de %ALCons en modelo, PDF e interfaz

A partir de este bloque, la clasificación de 6 categorías de D-019 es la
**clasificación operativa vigente del software**. Solo cambió la
clasificación cualitativa del %ALCons; no se tocaron fórmulas, el cálculo
numérico, la distancia crítica, RT60 (Sabine/Eyring), el diseño visual del
PDF, la navegación ni ningún otro módulo.

- **`Modelo/alcons2.py::evaluar_alcons`**: umbrales actualizados de
  1,4/5/11,4/24,4/47 a 1,4/4,8/11,4/24,2/46,5 (mismos 6 nombres de
  categoría, misma inclusión del límite superior).
- **`Datos/utils/reportePDF.py::NIVELES_ALCONS`**: mismos umbrales nuevos;
  sin cambios en el diseño visual del reporte.
- **`Vista/ventInteligibilidad.py`**: el panel estático "Escala %ALCons"
  (antes 5 categorías con umbrales 0–2/2–5/5–10/10–15/>15 %, ajenos al
  modelo) se corrige por código — sin tocar `inteligibilidadHabla.ui` ni su
  `.py` generado (mismo criterio que D-011) — para mostrar las 6 categorías
  vigentes, incluyendo un bloque nuevo para "Crítico" que antes no existía
  en esa pantalla.
- **Pruebas**: los 11 límites exactos y 4 valores representativos pedidos
  coinciden con lo esperado en modelo y PDF; barrido de 0–200 % en pasos de
  0,001 sin huecos ni valores sin clasificar; los 23 salones de
  `Datos/salones.py` mantienen `sabine_rt`/`eyring_rt`/%ALCons numérico/Dc
  idénticos a antes de este bloque (ninguno cruza un umbral que cambió, así
  que su clasificación textual tampoco cambió); PDF se sigue generando;
  arranque e imports sin excepciones. Detalle en
  `docs/02_Modelo_Acustico_y_Datos/ALCONS_CLASSIFICATION_REVIEW.md` §15.
- **Documentación**: `docs/06_Historial_y_Decisiones/DECISIONS.md` (D-019 marcada como implementada;
  D-018 anotada como antecedente de los umbrales que usó antes de D-019),
  `docs/02_Modelo_Acustico_y_Datos/ACOUSTIC_MODEL.md` §5, `docs/03_Modulos_y_Requisitos/REPORTS.md` y `docs/03_Modulos_y_Requisitos/REQUIREMENTS.md`
  actualizados con los nuevos números; `docs/02_Modelo_Acustico_y_Datos/ALCONS_CLASSIFICATION_REVIEW.md`
  actualizada de punta a punta (ya no describe una propuesta pendiente, sino
  la decisión implementada, manteniendo la distinción entre lo que viene de
  la fuente bibliográfica y lo que es decisión operativa del proyecto).
- **No incluido a propósito** (fuera del alcance de este bloque): rediseño
  visual del Módulo 2, Módulo 1, Módulo 3, D-016, D-017, limpieza de
  `Modelo/%alcons.py` (legacy, sin uso, conserva su propia clasificación
  antigua), `print()` de diagnóstico, cualquier otra refactorización.

## 2026-10-11 — Criterio operativo de clasificación del %ALCons (D-019): solo documentación

Ningún archivo de código, `.ui` ni PDF se modificó. Se registró el análisis
metodológico y la decisión en `docs/02_Modelo_Acustico_y_Datos/ALCONS_CLASSIFICATION_REVIEW.md` (nuevo)
y `docs/06_Historial_y_Decisiones/DECISIONS.md` (D-019): el equipo aprobó un criterio operativo de 6
categorías para el %ALCons (límites 1,4/4,8/11,4/24,2/46,5), distinguiendo
explícitamente qué proviene de la fuente bibliográfica consultada (Duran
Uron et al., 2025) y qué es decisión propia del proyecto (cierre de huecos
entre categorías, categoría "Crítico"). **No implementado todavía**: el
código (`Modelo/alcons2.py`), el PDF (`Datos/utils/reportePDF.py`) y el
panel estático del formulario de Inteligibilidad siguen con sus escalas
actuales, ya documentadas como distintas entre sí. Notas de coherencia
añadidas (sin cambiar lo que describen) en `docs/02_Modelo_Acustico_y_Datos/ACOUSTIC_MODEL.md` §5,
`docs/03_Modulos_y_Requisitos/REPORTS.md` y `docs/03_Modulos_y_Requisitos/REQUIREMENTS.md` (RF-07). Se registró además,
como fuente de referencia para futuras investigaciones (sin usarla para
justificar esta decisión), el documento de Rodríguez Barraza y Jimeno
Martínez (2020) sobre el Bloque H. El Bloque 2 (Inteligibilidad, UI) sigue
en pausa hasta que se apruebe la implementación (ver `docs/00_General/HANDOFF.md`).

## 2026-09-19 — UX-07: estandarización visual de los reportes PDF

Solo `Datos/utils/reportePDF.py` (más documentación). Sin cambios en fórmulas,
RT60/Sabine/Eyring/%ALCONS/Peutz, resultados, estructuras de datos, nombres
públicos, firmas, flujo de guardado ni número de páginas de los casos normales
(3, 4 y 1). Sistema descrito en `docs/03_Modulos_y_Requisitos/REPORTS.md`; decisión D-018.

- **Encabezado único** `_header` (logo blanco `logoBN.png` a la izquierda,
  título, subtítulo y fecha en líneas separadas): el logo ya no se superpone a
  la fecha (antes x 504–536 sobre x 427–540). Sirve a RT, Inteligibilidad y
  variantes futuras.
- **Marca de agua retirada** del flujo; `_marca_agua` se conserva documentada
  y sin uso.
- **%ALCONS de 6 niveles** (Excelente/Buena/Regular/Pobre/Mala/Crítico) con
  los límites de `docs/02_Modelo_Acustico_y_Datos/ACOUSTIC_MODEL.md` §5; antes la barra tenía 5 niveles
  hasta 20 %. `_bloque_alcons` compartido por el reporte independiente y la
  página 4 del RT. Se añadió el color del 6.º nivel (Crítico).
- **Ancho útil común (468 pt)** para tablas, tarjetas y filetes (antes
  490/440/468/480/546); tipografía, márgenes y espaciados en constantes.
- **Tablas**: columnas proporcionales, texto ajustado con `simpleSplit` (antes
  truncado a 28/22 caracteres), paginación con encabezado repetido (antes 25
  filas invadían el pie), filas de referencia 500/1000/2000 Hz resaltadas
  completas.
- **Identificación del aula** (`Tipo`, `aulas`) en la ficha y el subtítulo solo
  si existen en los datos.
- **Ortografía**: tildes y signos en los textos propios; unidades (m, m², m³,
  s, %) y decimales uniformes (solo al imprimir).
- **Conclusión**: caja con relleno uniforme y alto calculado (antes el texto
  quedaba a ~4 pt del borde inferior).
- **Semáforo** con ✓/✗ dibujados con trazos de ReportLab (sin emojis).
- `Recursos/estilos/paleta.py`: los colores institucionales del PDF se
  derivan de ahí.
- **Cambios de texto a revisar**: "≤ 0.8 s" pasó a "menor o igual a 0.8 s"
  (Helvetica estándar no tiene `≤`); el %ALCONS "Crítico" ahora tiene su propio
  color. Los parámetros del cálculo se imprimen con unidad.
- Pruebas (`docs/05_Calidad_y_Validacion/TESTING.md`, punto 8): 23 salones y casos de contenido largo
  sin desbordes ni solapes; números del PDF idénticos al modelo; escala
  idéntica a `evaluar_alcons` en 288 valores; revisión visual rasterizada.
- No incluido a propósito: feedback al guardar (D-017).

## 2026-09-18 — Módulo 1 (Tiempo de Reverberación): pantalla de resultados y flujo de guardado

Cierre visual del recorrido Inicio → Formulario RT → Resultados → Guardar
PDF. El formulario RT no se modificó (verificado píxel a píxel contra una
captura previa) y pasa a ser la referencia visual. Los ajustes se hicieron por
código (criterio de la entrada del 2026-09-14); la única excepción es la
eliminación de una declaración inválida en `vistaGraficaRT.ui` (ver
"Ajustes finales"). No se tocó el modelo acústico: los
resultados de los 23 salones (`sabine_rt`, `eyring_rt`, reporte de
inteligibilidad y detalle) son idénticos a los del commit anterior
(comparados salón por salón).

### Problemas corregidos (P1)

- **Flujo bloqueado** (`Modelo/calculoRT2.py`, `graficar_rt60`): el
  `plt.show()` abría una ventana extra de matplotlib y bloqueaba la
  aplicación hasta cerrarla (backend `qtagg`, medido en pantalla real). Se
  eliminó; el gráfico ya se muestra dentro de la pantalla a partir del
  buffer. Solo presentación: datos y curvas idénticos.
- **Resultado principal oculto** (`Vista/ventGraficaRT.py`): la pantalla
  abría en la pestaña de Inteligibilidad de un acordeón y el resultado de
  RT (tabla, Tr MID, veredicto, conclusión) quedaba colapsado. El acordeón
  se reemplazó por una columna de tarjetas en orden de importancia:
  veredicto → Tr MID → tabla por banda → conclusión → inteligibilidad. Se
  reutilizaron los widgets existentes (`tableRT`, `labelIndicador`,
  `indicador`, `labelResumeSabine`, `labelConclusion`, `labelAlcons`,
  `labelEvaluacion`); el acordeón heredado queda oculto, sin eliminarse.
- **Regresión propia de la fase de responsividad** (`ventGraficaRT.py`,
  `ventInfoBD.py`): `setStretchFactor(frameMedium, 1)` sobre los stretch 1
  y 1 del `.ui` dejó barra superior, contenido y barra inferior en 1:1:1
  (bandas vacías enormes). Ahora barras a 0 y contenido a 1, también en
  Base de Datos.
- **Veredicto ÓPTIMA / NO ÓPTIMA**: antes un cuadro de color diminuto. Ahora
  tarjeta destacada con icono (✓ `controlar.png` / ✗ `cruz.png`), texto
  grande y criterio visible (Tr MID ≤ 0.8 s, BB93); no depende solo del
  color. El criterio matemático no cambió.
- **Ventanas pequeñas**: a menos de 1100 px el gráfico y el panel se
  apilan (antes miniatura ilegible y panel cortado); a menos de 560 px el
  pie usa botones compactos. La altura del gráfico sigue a su ancho
  (misma relación de aspecto) sin losa blanca alrededor.

### Mejoras (P2)

- Tr MID en dos mosaicos con cifra destacada; el borde de cada uno repite
  el color de su curva en el gráfico. La tabla se restiló al tema oscuro
  del formulario, sin edición ni selección, y resalta las bandas 500, 1000
  y 2000 Hz que alimentan el Tr MID; su alto sigue siendo el de sus filas.
- Inteligibilidad: aplicada → tarjeta con `%ALCONS` grande, categoría y
  explicación; no aplicada → nota discreta al final, sin cifra ni acento.
  Icono de módulo reutilizado (`terapia-musical.png`, el de "Iniciar
  análisis").
- Sin emojis en la pantalla (🔊 🗣️ ⚠️ 📊 eliminados).
- Barra superior, botón "Atrás", barra inferior y botón principal tomados
  del formulario RT y centralizados en `Recursos/estilos/estilo.py`
  (`estiloBotonAtras`, `estiloBarraSuperior`, `estiloBarraInferior`,
  `estiloTarjeta`, `estiloTexto`) para reutilizarlos en los módulos 2 y 3.
  "Ir al Inicio" es ahora acción secundaria y "Guardar Reporte PDF" la
  principal (224×34 px, igual que "Iniciar Análisis"). Se quitó el
  chevron que se había puesto en "Ir al Inicio": duplicaba el significado
  de "Atrás".
- Gráfico: la línea roja de 0.8 s aparece rotulada en la leyenda ("Límite
  0.8 s (BB93)") y se guarda a 150 dpi (antes 100) para no verse borroso
  al ampliarse. Título "Reporte Final" → "Resultados del análisis" con
  subtítulo (y aula, si viene de la Base de Datos).
- Constantes nuevas reutilizando valores ya presentes: `paleta.py`
  (`TEXTO_PRINCIPAL/SECUNDARIO`, `ESTADO_OPTIMO/NO_OPTIMO` = verde menta y
  rojo suave de la paleta categórica, `SERIE_SABINE/EYRING` = colores del
  gráfico) y `tipografia.py` (`TITULO_PANTALLA`, `VALOR`).

### Pruebas

Flujo real formulario → cálculo → resultados → Atrás / Ir al Inicio →
Guardar PDF (diálogo simulado; cancelar no crea archivo) con y sin
inteligibilidad y con el backend por defecto de matplotlib (sin
bloqueo); tabla y Tr MID coinciden con el modelo; capturas en 1920×1080,
1366×768, 800×600 y 500×400; imports de todos los módulos; arranque real
de la aplicación.

### Ajustes finales (misma fecha)

- **`Unknown property box-shadow`**: lo emitía `Ui_formGraficoRT.setupUi`
  (`Vista/archivos_pyGenerados/vistaGraficaRT.py`, `infoRT.setStyleSheet`,
  17 veces por apertura de resultados), originado en
  `Vista/archivos_qtDesigner/vistaGraficaRT.ui`. `box-shadow` no existe en
  el QSS de Qt (no genera sombra) y `infoRT` es el panel blanco heredado,
  hoy oculto; la declaración nunca tuvo efecto. Se eliminó esa única línea
  en el `.ui` y, a mano y en sincronía, en su `.py` generado (regenerar con
  `uic` 6.11.2 añade ruido de versión; además el `.py` ya difería del `.ui`
  en otras líneas previas: geometrías, `setCurrentIndex`, tamaño del título).
  Comprobado con un manejador de mensajes de Qt (sin silenciar): 0 avisos,
  también en la plataforma real (Wayland). Queda otra ocurrencia en
  `tiempoReverberacionUI2.ui`, `.ui` huérfano que ninguna pantalla carga.
- **Tiempo de Reverberación como un único bloque** (`ventGraficaRT.py`):
  veredicto, Tr MID (Sabine y Eyring), tabla por banda y conclusión viven
  ahora dentro de una sola tarjeta con encabezado "Tiempo de
  Reverberación", separadas por líneas finas. Mismos valores, tamaños,
  tipografía y colores. Inteligibilidad sigue como bloque independiente
  debajo, con su propio encabezado "Inteligibilidad del Habla" (atenuado
  cuando no se calculó) y `%ALCONS` rotulado junto a la cifra.
- **Gráfico centrado verticalmente** con `Qt.AlignVCenter` en el layout
  (antes `AlignTop`); la altura sigue a su ancho, sin cambios de relación de
  aspecto. Matiz: cuando el panel es más alto que la ventana (p. ej.
  1366×768) se centra respecto a todo el contenido, por lo que en la
  primera pantalla queda desplazado hacia abajo. Alternativa si se prefiere
  que siempre se vea completo: alinear arriba solo mientras exista scroll
  (señal `rangeChanged` de la barra vertical).
- Iconos de encabezado: el de Tiempo de Reverberación reutiliza
  `ondas-de-audio.png` y el de Inteligibilidad `terapia-musical.png`, los
  mismos que identifican cada módulo en "Iniciar análisis".

### Diagnóstico (sin implementar): mover y redimensionar la ventana

- Solo `VentanaPrincipal` (`Vista/main.py`) hereda de `VentanaConBarra`
  (`Vista/ventanaBarraTitulo.py`); el resto de pantallas son páginas de su
  `QStackedWidget`. Cambiar `VentanaConBarra` afecta a **una** ventana, no
  a los módulos.
- **Mover**: existe (`mousePressEvent`/`mouseMoveEvent` con `self.move()`),
  pero `move()` no tiene efecto en Wayland (plataforma real de este equipo:
  el compositor decide la posición). Funciona en Windows/X11. La solución
  portable es `windowHandle().startSystemMove()` (disponible en PySide6).
- **Redimensionar**: no existe código. `Qt.FramelessWindowHint` elimina los
  bordes nativos y nada los reemplaza. No es intencional: no hay
  `setFixedSize`; el mínimo (1087×584) sale de los layouts y no hay máximo.
  Portable: `startSystemResize(bordes)` sobre una franja de borde de la
  ventana (los widgets hijos cubren todo el borde, así que haría falta un
  margen pequeño o seguimiento del ratón).
- Hallazgo aparte: `VentanaConBarra.maximizado` inicia en `False` pero la
  app arranca con `showMaximized()`, así que el primer clic en el botón de
  maximizar no hace nada visible y hace falta un segundo para restaurar
  (debería usarse `isMaximized()`).
- Riesgo/tamaño: bajo-medio, ~40 líneas en un solo archivo, sin tocar los
  módulos; solo puede validarse de forma interactiva (arrastrar/redimensionar
  con ratón) en el equipo del usuario. Recomendación: bloque separado.

### Documentación (misma fecha)

Nuevo `docs/04_Interfaz_y_Recursos/RESOURCES.md` (inventario verificado de iconos/GIF/estilos,
reglas, formato para nuevos iconos y lista viva de iconos que podrían
necesitarse). Actualizados: `docs/03_Modulos_y_Requisitos/REQUIREMENTS.md` (requisitos de interfaz
RNF-UI-01 a 11 y de entorno), `docs/06_Historial_y_Decisiones/DECISIONS.md` (D-011 a D-017),
`docs/00_General/CURRENT_STATE.md`, `docs/00_General/HANDOFF.md` (próximos pasos), `docs/05_Calidad_y_Validacion/TESTING.md`
(procedimiento de verificación de UI), `docs/01_Arquitectura_y_Desarrollo/DEPENDENCIES.md` (entorno Linux;
`requirements.txt` sin cambios), `docs/04_Interfaz_y_Recursos/UI_INVENTORY.md` y `MANIFEST.json`.

### Pendiente (P3, no implementado)

- Eje X del gráfico en escala logarítmica (las etiquetas de 125/250 Hz se
  solapan con eje lineal): cambia la apariencia de la figura de la tesis;
  requiere decisión.
- Iconos dedicados de "inicio" y "guardar": hoy ambos botones son solo
  texto. Solo si se aprueba crear recursos nuevos.
- Por debajo de ~420 px de ancho el encabezado desborda unos píxeles.
- `llenar_tabla_resultados` formatea con `:.2f` y fallaría con un valor
  `"Infinito"` (banda sin absorción); es lógica de datos, no se tocó.
- El prefijo `⚠` de los mensajes de validación del formulario RT y de los
  manejadores de objetos (símbolo de texto, no emoji) se dejó: el
  formulario es la referencia.
- Los botones "Ir al Inicio" de Inteligibilidad y Base de Datos aún llevan
  el chevron de la fase anterior; se alinean al patrón al hacer esos
  módulos.

### Propuesta documentada (no implementada): feedback al guardar el PDF

`ReportePDF.reporte_tiempo_reverberacion` (`Datos/utils/reportePDF.py`) no
muestra ningún mensaje al guardar ni al fallar (no hay `try/except`; el
otro reporte, de inteligibilidad, sí informa éxito y error) y devuelve
`None` tanto si se guardó como si se canceló. Propuesta: que devuelva la
ruta (o `None` si se cancela) y que la vista muestre un `QMessageBox` de
éxito ("Reporte guardado en: …") y de error con el mensaje de la
excepción, igual que el reporte de inteligibilidad. Requiere aprobar el
cambio de firma/lógica de esa función.

## 2026-09-14 — UI/UX: responsividad + auditoría profunda de checkbox/ComboBox/navegación

Dos fases de trabajo sobre `Vista/`, aprobadas por bloques pequeños y
verificadas tras cada uno (ver `docs/04_Interfaz_y_Recursos/UI_INVENTORY.md` para el inventario
de `.ui` activos/huérfanos que sirvió de base). No se tocó ninguna
fórmula, cálculo, dato de las 23 aulas, ni la arquitectura MVC+S. No se
modificó ningún `.ui` directamente: todos los ajustes se aplicaron por
código en el controlador correspondiente (`setStyleSheet`/`setIconSize`/
`sizePolicy`/`setAlignment` tras `setupUi`), porque regenerar los `.ui`
con el `pyside6-uic` de este entorno (6.11.2) frente a la versión con la
que fueron generados originalmente (6.5.2) introduce ~28 líneas de ruido
de versión por archivo no relacionado con el cambio real. Queda
`POR VALIDAR` si en el futuro se prefiere absorber ese ruido y editar
los `.ui` directamente en una máquina con Qt Designer funcional.

### Fase 1 — Responsividad (T-UI-01 a T-UI-08)

- Creado `Recursos/estilos/paleta.py`: centraliza colores que estaban
  repetidos como literales (acento `#7ec8f7`, institucionales
  `AZUL_UA`/`NARANJA_UA`, paleta categórica de superficies de Base de
  Datos). `Vista/ventInfoBD.py` pasa a usar estas constantes;
  verificado que los valores resultantes son idénticos a los
  anteriores.
- `Vista/ventGraficaRT.py`: el gráfico de RT ya no se escala a una
  altura fija de 450px; ahora crece con la ventana conservando su
  relación de aspecto (`QSizePolicy.Expanding` + `eventFilter` sobre el
  `QLabel` + stretch factors). La tabla de resultados conserva su
  tamaño fijo a propósito. Se agregó icono a "Ir al Inicio".
- `Vista/ventInfoBD.py`: el contenedor de cards con scroll reclama el
  espacio vertical disponible (stretch factors); se corrigió la ruta
  rota del GIF de transición (`Recursos/gifs/ondas.gif`); icono
  agregado a "Ir al Inicio".
- `Vista/ventInteligibilidad.py`: icono agregado a "Ir al Inicio".

### Fase 2 — Auditoría profunda de UX (bloques UX-B1 a UX-B5)

- **Checkbox** (`Vista/ventTiempoReverberacion.py`): los 6 checkboxes de
  superficie + "Incluir inteligibilidad" solo cambiaban de tinte al
  marcarse (sin glifo de check), a diferencia de "Objetos adicionales"
  que sí mostraba un ✓. Unificados con el mismo icono
  (`Recursos/iconos/controlar.png`) para los 7.
- **ComboBox — flecha** (nuevo): ningún ComboBox de la app mostraba una
  flecha de despliegue propia (solo la nativa de plataforma). Se creó
  `Recursos/iconos/angulo-abajo.png` (y `angulo-arriba.png` para los
  `QSpinBox`/`QDoubleSpinBox`), derivados rotando el `angulo-derecho.png`
  ya existente — mismo trazo, sin recurso arbitrario. Aplicado en
  `tiempoReverberacionUI` (ComboBox principal + `QDoubleSpinBox` de
  inteligibilidad, a pedido explícito), `infoBD` (ComboBox de aula) y
  `estiloObjeto` (ComboBox de cada fila de objeto).
- **ComboBox — popup ilegible** (`Recursos/estilos/estilo.py`,
  `estiloObjeto`): el desplegable de materiales por objeto tenía CSS
  inválido (`rgba(255,255,255)` sin alfa, typo `background: withe`), que
  Qt no podía interpretar (confirmado por el warning
  `QCssParser::parseColorValue` reproducido en ejecución). Corregido al
  mismo esquema oscuro (`#001a4d` + texto blanco) que ya usa el resto de
  la app.
- **Alineación de Inicio** (`Vista/main.py`): el texto "Selecciona una
  opción para comenzar" y los botones "Iniciar Análisis"/"Ayuda" no
  compartían el mismo eje de centrado (120px de diferencia medidos en
  1920×1080). Corregido alineando los tres al centro de la columna;
  verificado en 1920×1080, 1366×768, 800×600 y 500×400 (diferencia final
  ≤17px en todos los casos).
- **Botón "Atrás"** (`Vista/ventInteligibilidad.py`,
  `Vista/ventGraficaRT.py`): tamaño unificado a 42×42 / icono 22×22 en
  toda la app (antes 45×45 con icono 22×22 o 30×30 según pantalla); se
  corrigió además que Gráfica RT tenía un `border-radius` que lo hacía
  ver menos circular que el resto.
- **Botón "Iniciar Análisis"** (`Vista/ventInfoBD.py`,
  `Vista/ventInteligibilidad.py`, `Vista/ventTiempoReverberacion.py`):
  ancho renderizado unificado a 224×34px exacto en las tres pantallas
  (fijar solo `min-width`/`max-width` no bastaba porque el `padding`
  propio de cada pantalla se sumaba de forma distinta; se fijó `padding`
  junto con el ancho). Se agregó un estado `:pressed` con el acento azul
  propio del botón (antes caía al `:pressed` genérico blanco/oscuro de
  la barra inferior) y `:disabled` donde faltaba.
- **Tipografía**: creado `Recursos/estilos/tipografia.py` (tamaños con
  nombre `TITULO`/`SUBTITULO`/`CUERPO`/`AUXILIAR`, sin aplicación
  masiva). Aplicado solo en dos puntos concretos: el texto introductorio
  de Inicio (9pt → 11pt) y las etiquetas "Objetos adheridos" de Base de
  Datos (8pt → 9pt, para igualarlas con el resto de etiquetas
  secundarias de esa misma pantalla).

### Verificación (ambas fases)

Tras cada bloque: imports completos de todos los módulos sin error,
arranque real de la aplicación maximizada sin excepciones, comprobación
en múltiples tamaños de ventana (1920×1080, 1366×768, 800×600, 500×400
según el caso), y verificación de que `sabine_rt`, `eyring_rt`,
`%ALCONS` y el total de 23 salones no cambiaron respecto a los valores
de referencia de sesiones anteriores.

## 2026-09-13 — Correcciones puntuales (mejoras #1-#3 del ranking de auditoría)

### Corregido

- `Datos/salones.py`: `obtener_salones()` no recibía `salonTipo3` ni
  `salonTipo19` (ya definidos en el archivo, con sus datos intactos).
  La lista `salones` pasaba de 21 a 23 elementos. Verificado:
  `len(salones) == 23` y tipos 1-23 sin huecos. No se modificaron los
  datos internos de ningún salón.
- `Modelo/calculoRT2.py` (`agregar_areas_materiales`): se agregó el
  `raise` faltante antes del `ValueError` que validaba que el área de
  objetos adheridos no supere el área de la superficie. Verificado:
  (a) un caso inválido ahora lanza `ValueError` correctamente; (b) el
  caso válido de referencia (`DiccionarioRecibido`) produce
  `sabine_rt`, `eyring_rt` y `reporte_inteligibilidad` idénticos byte
  a byte a los obtenidos con el código anterior al cambio (comparado
  contra el commit previo). Ninguna fórmula fue modificada.
- `Controlador/Controlador.py` (`obtener_coeficientes_materiales`): se
  agregó una verificación de `None` para `materiales_dos` (mismo
  patrón ya usado en `obtener_lista_materiales`), evitando un
  `AttributeError` no controlado si la carga del Excel de coeficientes
  falla. Verificado: el camino feliz (Excel cargado) produce
  exactamente los mismos resultados que antes; el camino de fallo
  simulado (`materiales_dos = None`) ahora degrada a `{}` en vez de
  lanzar una excepción sin manejar. No se cambiaron coeficientes ni la
  fuente de datos (Excel).

### Verificación

- Smoke test de imports de todos los módulos de `Vista`, `Controlador`,
  `Modelo`, `Datos`: sin errores.
- Arranque de `Vista/main.py`: sin excepciones, ventana creada
  correctamente.

## 2026-09-12 — Entorno reproducible en Linux/SteamOS

### Confirmado

- Punto de entrada real: `Vista/main.py`. Ejecución equivalente a la
  configuración de PyCharm (`WORKING_DIRECTORY=Vista`,
  `ADD_CONTENT_ROOTS=true`): `cd Vista && PYTHONPATH=.. python main.py`.
- Dependencias directas confirmadas por auditoría de imports: PySide6,
  pandas, openpyxl (motor de `pandas.read_excel` para `.xlsx`),
  matplotlib, reportlab.
- Entorno probado: Python 3.13.15, PySide6 6.11.2, pandas 3.0.5,
  openpyxl 3.1.5, matplotlib 3.11.2, reportlab 5.0.1.
- Se creó `requirements.txt` en la raíz con estas versiones fijadas.

### Corregido

- `Modelo/excel.py`: las rutas a `Datos/coeficientes.xlsx` y
  `Datos/coefs_absorcion.xlsx` usaban separadores `\\` (Windows)
  incrustados en la cadena, lo que impedía localizarlos en Linux. Se
  cambió a segmentos separados en `os.path.join` (sin alterar nombres
  de variables ni lógica). Verificado: ambos Excel cargan correctamente
  en Linux tras el cambio.

### Pendiente / observado (no modificado en esta tarea)

- `Vista/ventInfoBD.py:392` y `Vista/ventInfoBD2.py:155` referencian
  `"Recursos/estilos/iconos/ondas.gif"`, ruta inexistente (el archivo
  real es `Recursos/gifs/ondas.gif`). Bug preexistente independiente
  del sistema operativo; no bloquea el arranque de la aplicación.
  POR VALIDAR con el equipo antes de corregirlo.
- `prueba.py` sigue como archivo legacy (PyQt5, `Recursos.MainWindow`
  inexistente); no se tocó.

## 2026-09-12 — Baseline para Claude Code

### Confirmado

- Repositorio actual: Room Acoustic.
- Bloque H: 23 tipos de salón.
- Datos de salones: diccionarios Python.
- Coeficientes: Excel.
- Inteligibilidad: Peutz/%ALCons.
- Word vigente identificado como `proyectoGradoSoftware.docx`.

### Auditoría inicial del snapshot

- Aplicación principal basada en PySide6.
- `Modelo/alcons2.py` es usado por la ventana de inteligibilidad.
- `Modelo/calculoRT2.py` es usado por el controlador de RT.
- Existen implementaciones alternativas/legacy.
- No hay suite de pruebas automatizadas.
- No existe `requirements.txt` ni `pyproject.toml`.

### Pendiente

- Verificar default branch real de GitHub.
- Crear pruebas de caracterización.
- Resolver/registrar duplicación de modelos.
- Auditar rutas de recursos.
- Formalizar dependencias.
- Revisar y actualizar capturas de la tesis cuando cambie la UI.
