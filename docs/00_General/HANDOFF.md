# Handoff

## Pendiente para la sesión de Claude Code — 2026-12-07 (Marco Referencial e inconsistencias)

La sesión de redacción académica reescribió el Marco Referencial (6.1, 6.2 y
6.3) del documento de grado como **sugerencias** en el Google Doc compartido.
No se modificó código. Lo siguiente queda para resolver desde Claude Code:

### 1. Distancia crítica de Peutz (D-022, POR VALIDAR)

- `Modelo/alcons2.py::generar_reporte()` usa `calcular_dc()` =
  `0.21 · √(V/TR2000)`, que en Peutz es la distancia **límite**, y
  `calcular_alcons()` la vuelve a multiplicar por 3.16 (factor aplicado dos
  veces).
- El documento de grado (6.1.5) adopta Carrión (1998): `Dc = 0.14 · √(Q·R)`
  y frontera `r = 3.16 · Dc`. Eso corresponde a activar
  `calcular_distancia_critica(Q, R)` (Opción A de D-022).
- Impacto en los 23 salones con r = 1,5 m: **ninguno** (todos quedan en el
  tramo cercano con ambas fórmulas). Cambia el comportamiento para distancias
  de oyente entre ≈ 2,1 m y ≈ 9 m.
- Hacer: decidir A o B, implementar, prueba de regresión sobre los 23
  salones, actualizar ACOUSTIC_MODEL §4.2 y D-022.

### 2. ᾱ usado en R

- `R = S·ᾱ/(1−ᾱ)` toma `inteligibilidad['coeficiente_medio']` fijo de
  `Datos/salones.py` (0,24 en varios tipos) en lugar de ᾱ = A/S calculado en
  `calcular_resultados()`. Decidir cuál usar (D-022, punto 3).

### 3. Diferencias con el estudio base (Rodríguez y Jimeno, 2020)

Para el capítulo de Resultados (no son errores del software, pero hay que
explicarlas):

- El estudio base reporta Dc = 0,019 m y aplica `%ALCons = 9·TR` a todos los
  salones (clasificación "pobre"; tipo 1: TR 1,89 s → 17,01 %). El software
  da 1,03 %–9,35 % (tramo cercano) con r = 1,5 m.
- TR a 2000 Hz distinto: tipo 1 = 1,19 s en el software frente a 1,89 s en
  el estudio base. Probable origen: coeficientes de absorción distintos
  (la fuente de los coeficientes del Excel sigue pendiente en
  `ACOUSTIC_DATA_CATALOG.md`).
- El estudio base usa 3,16 (no 3,5). El 3,5 solo aparecía en el Word del
  equipo y ya se corrigió en el Marco Referencial.

### 4. Coherencia con el documento de grado

- Metodología: retirar o matizar "validación mediante mediciones reales"; no
  hay mediciones propias (usar los términos de EVIDENCE_MATRIX).
- Bibliografía: la entrada ANSI/ASA S12.60:2010 no se agregó (la NTC
  4595:2025 la cita; agregar solo si el texto la cita directamente).
- Escala de %ALCons de seis niveles: el documento explica que "aceptable" de
  Carrión aparece como "regular" en el software. Si se prefiere, unificar el
  rótulo en la interfaz y el PDF.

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

