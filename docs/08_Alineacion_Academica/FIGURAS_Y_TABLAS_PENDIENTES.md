# Figuras y tablas pendientes del documento (capítulos 7 y 8)

Inventario para el equipo. Ninguna figura existente se borró del Google Doc:
las propuestas quedan como notas de edición en el capítulo 8 y aquí.
Las fuentes PlantUML propuestas están en `figuras/` (no se renderizaron en
esta sesión: no había `plantuml.jar` disponible).

Estado: **existente** (está en el Doc), **actualizar** (está pero
desactualizada), **nueva** (propuesta, no existe), **pendiente** (depende de
resultados que aún no hay).

## Figuras existentes (capítulo 8)

| Fig. | Contenido | Estado | Acción propuesta |
|---|---|---|---|
| 7 | Arquitectura de carpetas MVC | actualizar | Incluir `criteriosRT.py` y `ventAyuda.py`; ver F-07. Evaluar si basta una sola figura de arquitectura (hoy hay también las Figuras 3 y 6 en el cap. 7). |
| 8 | Pantalla de inicio | actualizar | Nueva captura cuando la interfaz se congele para la entrega. |
| 9 | Menú principal (selección de análisis) | actualizar | Ídem. |
| 10 | Formulario de tiempo de reverberación | actualizar | Ídem. La captura actual muestra «Activar Windows». |
| 11 | Ventana de aula 209-210 (Bloque H) | actualizar | Ídem; la base de datos ahora usa tarjetas. |
| 12 | Resultados de TR | actualizar | Ídem; debe mostrar el veredicto NTC 4595:2025/BB93. |
| 13 | Flujo de navegación | actualizar | Reemplazar por F-13 (incluye Ayuda y la pantalla de resultados de inteligibilidad). |

## Figuras nuevas propuestas

| Código | Contenido | Ubicación | Fuente |
|---|---|---|---|
| F-02 | Diagrama de actividades del cálculo (A → TR → Tr MID → criterios; R → Dc → %ALCons) | 8.2.1.3 (o mover la Fig. 2 aquí) | `figuras/F-02_actividades_calculo.puml` |
| F-07 | Arquitectura por capas actualizada | 8.2.2.1 | `figuras/F-07_arquitectura_capas.puml` |
| F-13 | Flujo de navegación actualizado | 8.2.2.3 | `figuras/F-13_flujo_navegacion.puml` |
| F-14 | Captura: formulario de inteligibilidad | 8.2.2.2 | captura |
| F-15 | Captura: resultados de inteligibilidad con la escala | 8.2.2.2 | captura |
| F-16 | Captura: menú de Ayuda | 8.2.2.2 | captura |
| F-17 | Captura: una página del reporte PDF | 8.2.2.2 / 8.2.2.4 | captura |
| F-18 | Modelo de datos (registro de salón ↔ hoja de coeficientes por nombre de material) | 8.2.2.5 | `figuras/F-18_modelo_datos.puml` |
| F-19 | Secuencia de una evaluación (formulario → controlador → modelo → resultados → reporte) | 8.2.3.2 | `figuras/F-19_secuencia_evaluacion.puml` |
| F-20 | Gráfica de Tr MID por tipo de salón con líneas de 0,6 s y 0,8 s | 8.3 | **pendiente**: requiere los resultados corregidos |

## Tablas pendientes de contenido

| Ubicación | Contenido | Depende de |
|---|---|---|
| 8.2.4.3 | Comparación software vs. hoja de referencia (23 tipos) | Correcciones de 8.2.4.2 y hoja de referencia del plan de pruebas |
| 8.2.4.4 | Resultados de la prueba de usabilidad | Decisión de hacer la prueba y su protocolo |
| 8.3 | Resultados de los 23 tipos (V, Tr MID Sabine/Eyring, veredicto, %ALCons, nivel) | Correcciones D-022 y nombres de materiales |
| 8.4 / Tabla 22 | Filas OE3 y OE4 | Decisión sobre las sugerencias de redacción de los objetivos |

## Marcadores del capítulo 7 que siguen abiertos

- Figura del marco metodológico (7.x): sin crear.
- Diagrama de Gantt / cronograma: sin crear.
- Flujo de actividades de verificación: revisar coherencia con 8.2.4.

## Formato de leyendas (2026-12-14, 17:40)

- Numeración de tablas y figuras sin cambios en esta revisión.
- Títulos sugeridos en Google Docs: Figuras 7–13 (Daniel) con los nombres de
  pantalla de la Tabla 11; Tabla 1 y Figuras 1, 3, 5 y 6 del cap. 7 con el
  formato "Tabla/Figura N. Título" (esta sesión).
- En Word: estilo único de leyenda (12 pt, NTC 1486:2022), "conservar con
  el siguiente" para que la leyenda no quede separada (Tabla 14, Figura 12)
  y "(Continuación)" en las tablas que pasan de página (6, 7, 8, 12–17,
  19–22; ya tienen la fila de encabezado fija en Google Docs).

## Notas

- Las Tablas 2 a 5 anteriores (fichas) eran tarea de Daniel; las nuevas
  Tablas 12 a 17 quedaron como sugerencia y deben confirmarse con él.
- Tablas 10 y 18 tienen la primera columna angosta en Google Docs; se
  ajusta en el paso final de formato en Word.
