# Plan de pruebas del software (2026-12-14)

Este plan desarrolla la Tabla 5 "Plan de pruebas del software" del capítulo 7
del documento de grado (7.4.3.4, fase de pruebas y verificación). Estado
general: **POR REALIZAR**. Se ejecuta después de aplicar las correcciones
del HANDOFF (Dc, ᾱ de R y materiales sin coeficiente), porque esas
correcciones cambian resultados.

Terminología (EVIDENCE_MATRIX): lo que produce este plan es software
"probado" y "verificado matemáticamente". No produce "validado
experimentalmente", porque no hay mediciones en sitio.

## 1. Herramienta

- `unittest` de la biblioteca estándar de Python. Es lo que ya usa
  `tests/test_criterios_rt.py`, así que no se agregan dependencias.
- Ejecutar todo desde la raíz del repositorio:
  `python -m unittest discover -s tests -v`
- Un archivo por módulo: `tests/test_calculo_rt.py`, `tests/test_alcons.py`,
  `tests/test_datos.py`, `tests/test_integracion.py`.
- Comparar decimales con `assertAlmostEqual(..., places=2)` o con una
  tolerancia explícita. Nunca con `==` sobre flotantes.

## 2. Pruebas unitarias (Modelo)

Cada caso tiene entradas simples y un resultado calculado a mano, para
poder revisarlo sin el software.

| Archivo | Función | Caso | Resultado esperado |
|---|---|---|---|
| test_calculo_rt.py | `calcular_areas_basicas(largo, ancho, altura)` | 10 × 5 × 3 | Frontal y trasera 15; izquierda y derecha 30; piso y techo 50 m² |
| test_calculo_rt.py | `agregar_areas_materiales` | Pared frontal de 15 m² con puerta de 2 m² | Área de la pared = 13 m² |
| test_calculo_rt.py | `agregar_areas_materiales` | Objetos adheridos que superan el área de la pared | Lanza `ValueError` |
| test_calculo_rt.py | `calcular_rt60_sabine` | V = 100 m³, A = 16,1 m² en todas las bandas | 1,00 s |
| test_calculo_rt.py | `calcular_rt60_eyring` | V = 100 m³, S = 100 m², A = 20 m² (ᾱ = 0,2) | 0,72 s (−0,161·100 / (100·ln 0,8) = 0,7215) |
| test_calculo_rt.py | `calcular_rt60_eyring` | ᾱ ≥ 1 (A ≥ S) | No falla; devuelve el valor de dominio inválido que hoy usa el código ("Infinito" o equivalente) |
| test_calculo_rt.py | Eyring vs Sabine | Cualquier caso con 0 < ᾱ < 1 | Eyring ≤ Sabine en todas las bandas |
| test_alcons.py | `calcular_constante_recinto` | S = 100 m², ᾱ = 0,2 | R = 25 m² |
| test_alcons.py | `calcular_distancia_critica` | Q = 2, R = 25 m² | Dc = 0,99 m (0,14·√50) |
| test_alcons.py | `calcular_alcons` tramo cercano | r = 1,5 m, TR = 1 s, V = 200 m³, Q = 2, Dc = 0,99 m (3,16·Dc = 3,13 m) | 1,125 % (200·r²·TR² / (V·Q)) |
| test_alcons.py | `calcular_alcons` tramo lejano | r = 5 m, TR = 1 s, mismos datos | 9 % (9·TR) |
| test_alcons.py | Frontera | r justo por debajo y por encima de 3,16·Dc | Cambia de fórmula exactamente en 3,16·Dc |
| test_alcons.py | `evaluar_alcons` | Un valor dentro de cada intervalo de la escala de Carrión, los valores intermedios entre intervalos y un valor > 46,5 % | Categoría esperada según 6.1.5 (incluida "crítico") |
| test_criterios_rt.py | `Modelo/criteriosRT.py` | Ya existe | Mantener |

Notas:
- Las pruebas de Dc y ᾱ se escriben **después** de implementar D-022
  (Opción A y ᾱ = A(2000)/S_total). Escribirlas antes fijaría el error
  actual.
- Los nombres de función son los actuales. Si cambian, actualizar este
  plan (regla de trazabilidad del CLAUDE.md).

## 3. Pruebas de datos

| Archivo | Qué se comprueba | Criterio |
|---|---|---|
| test_datos.py | Cada material de los 23 tipos de salón existe en `coefs_absorcion.xlsx` | Ninguno falta (hoy fallaría: tipos 8, 9, 14, 15, 16 y 17; HANDOFF punto 4) |
| test_datos.py | Cada material de la tabla tiene seis coeficientes numéricos entre 0 y 1 | Sin vacíos ni valores fuera de rango, salvo excepciones documentadas (p. ej. espumas con 1,07 por el método de ensayo) |
| test_datos.py | Los 23 tipos tienen dimensiones positivas | Sí |

## 4. Verificación matemática (hoja de referencia)

- Una hoja de cálculo independiente del código (no generada por él)
  calcula para los 23 tipos: áreas, A por banda, TR Sabine, TR Eyring,
  Tr MID, R, Dc y %ALCons con r = 1,5 m y Q = 2.
- `tests/test_integracion.py` compara esos valores con
  `calcular_resultados()`.
- Tolerancia: 0,01 s en el TR y 0,1 puntos en el %ALCons (redondeo).
- La hoja se guarda en el repositorio (por ejemplo
  `docs/05_Calidad_y_Validacion/verificacion_23_tipos.xlsx`) y se cita en el
  capítulo 8 como evidencia.

## 5. Pruebas de integración y de humo

- Seguir la verificación manual de `TESTING.md` (arranque con plataforma
  `offscreen`, flujo del módulo 1, exportación PDF con cabecera `%PDF-`).
- Automatizar lo que se pueda en `tests/test_integracion.py`: evaluar los 23
  tipos y generar el reporte sin errores.

## 6. Prueba de usabilidad (después de los ajustes)

- Participantes: 5 usuarios que no hayan participado en el desarrollo.
- Tareas: (1) evaluar un aula ingresando sus datos; (2) consultar un salón
  de la base de datos del Bloque H; (3) exportar el reporte PDF.
- Registro por tarea: completada sí/no, tiempo, errores y dificultades
  observadas.
- Cuestionario sugerido al final: System Usability Scale (SUS, Brooke,
  1996), 10 preguntas. Si se usa, agregar la referencia a la bibliografía.
- Criterio de aceptación: POR DEFINIR por el equipo antes de aplicar la
  prueba.

## 7. Registro de resultados

- Cada ejecución se registra en `CHANGELOG.md` con la fecha, el número de
  pruebas y los fallos.
- Cada error encontrado se convierte en una prueba de regresión (TESTING.md,
  nivel 5).
- Los resultados alimentan el capítulo 8 y el objetivo específico 3.
