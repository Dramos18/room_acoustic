# Matriz de trazabilidad: objetivos, actividades, evidencias y estado

Corte: 2026-12-02. Esta matriz es la base directa para redactar el capítulo
de Conclusiones. Los estados **no son equivalentes entre sí** — se usan con
el significado exacto definido abajo, siguiendo la instrucción explícita
de no confundir implementación con prueba, ni prueba con validación.

## Definición de estados

| Estado | Significado |
|---|---|
| **Implementado** | El código existe y se ejecuta en el software real. |
| **Documentado** | Existe descripción escrita (Word o `docs/`) de cómo funciona. |
| **Probado (funcional)** | Se ejecutó con entradas controladas y no falló; no implica exactitud frente a una referencia externa. |
| **Verificado (matemáticamente)** | El resultado se contrastó contra la formulación teórica de referencia (Sabine, Eyring, Peutz) y coincide. |
| **Validado (experimentalmente)** | El resultado se contrastó contra una medición física independiente, con instrumento, condiciones y análisis de error documentados. |
| **Pendiente** | No existe evidencia todavía. |
| **No cumplido** | Se intentó o se declaró, pero no se logró, y se documenta como tal. |

## Objetivo General

*"Desarrollar un software especializado para evaluar la acústica en aulas
de clase, mediante el análisis del tiempo de reverberación y la
inteligibilidad del habla, con el fin de proporcionar datos precisos que
permitan optimizar las condiciones acústicas en entornos educativos."*

| Estado | Evidencia |
|---|---|
| Implementado | M1, M2, M3, Ayuda V1 — software completo y en ejecución |
| Documentado | Este repositorio, `docs/00_General/CURRENT_STATE.md` |
| Cumplimiento | **Parcial**: el software evalúa y calcula; "proporcionar datos precisos" depende del Objetivo 3, no cumplido en su componente experimental |

## Objetivo Específico 1 — Algoritmos de cálculo acústico

| Actividad exigida | Funcionalidad/resultado | Evidencia | Fuente | Estado |
|---|---|---|---|---|
| Calcular tiempo de reverberación | `Modelo/calculoRT2.py` (Sabine, Eyring) | Código activo, regresión de 23 salones | Repositorio | Implementado, probado, **verificado matemáticamente** |
| Calcular inteligibilidad del habla | `Modelo/alcons2.py` (`AlconsCalculator`, Peutz) | Código activo, D-019/D-020 | Repositorio | Implementado, probado, **verificado matemáticamente** |
| Precisión frente a la realidad física | — | Ninguna | — | **Pendiente** (depende del Objetivo 3) |

**Estado del objetivo: verificado matemáticamente; validación experimental pendiente.**

## Objetivo Específico 2 — Interfaz intuitiva, amigable y accesible

| Actividad exigida | Funcionalidad/resultado | Evidencia | Fuente | Estado |
|---|---|---|---|---|
| Ingresar datos de las aulas | Formularios M1/M2/M3 con validación inline | `docs/04_Interfaz_y_Recursos/UI_INVENTORY.md` | Repositorio | Implementado, documentado |
| Visualizar resultados de forma clara | Pantallas de resultados dedicadas, responsive (4 resoluciones) | Capturas reales, `TESTING.md` | Repositorio | Implementado, probado |
| Ser "intuitiva y accesible" | — | Sin inspección heurística formal ni prueba con usuarios | — | **Pendiente** — depende de ejecutar la evaluación de usabilidad propuesta (ver `ACADEMIC_ALIGNMENT.md` §10.1); requiere primero un ejecutable distribuible |

**Estado del objetivo: implementado y probado funcionalmente; evaluación formal de usabilidad pendiente, con una dependencia nueva (empaquetado) todavía sin resolver.**

## Objetivo Específico 3 — Validar mediante mediciones reales

| Componente del objetivo | Evidencia | Estado |
|---|---|---|
| Validar mediante mediciones reales | Ninguna — ni en este software ni en el antecedente de Rodríguez y Jimeno (2020), que también careció de instrumentos | **No cumplido** |
| Generar informe técnico sobre precisión | Reportes PDF existen, pero describen el cálculo, no un análisis de error frente a mediciones | Parcial |
| Generar informe técnico sobre usabilidad | No existe | **Pendiente** |

**Estado del objetivo: no cumplido en su componente experimental — decisión
de los autores (2026-12-02): declarar como limitación explícita en
Conclusiones, sin modificar la redacción del objetivo. Ver
`ACADEMIC_ALIGNMENT.md` §10 para el texto propuesto.**

## Objetivo Específico 4 — Personalización de análisis, modelos y salidas

| Actividad exigida | Funcionalidad/resultado | Evidencia | Estado |
|---|---|---|---|
| Ajustar parámetros | Dimensiones, materiales, objetos, parámetros de inteligibilidad — todos editables por el usuario | Formularios M1/M2 | Implementado, probado |
| Ajustar modelos de cálculo | Sabine y Eyring se calculan siempre ambos; no hay selección entre modelos alternativos | Código activo | **No implementado como personalización** — es una característica fija, no una opción |
| Ajustar formatos de salida | Solo PDF; no hay otro formato exportable | Código activo | **No implementado** — un solo formato existe |

**Estado del objetivo: cumplimiento parcial — la personalización de
parámetros sí existe; la personalización de modelos y de formato de salida,
tal como está redactado el objetivo, no corresponde a lo implementado. Esto
es una inconsistencia entre el objetivo y el software real que debe
presentarse al director (no se reformula por iniciativa propia).**

## Resumen ejecutivo de la matriz

| Objetivo | Veredicto en una frase |
|---|---|
| General | Parcialmente cumplido — el software funciona; falta la componente de precisión validada |
| 1 (algoritmos) | Cumplido como verificación matemática; no como validación experimental |
| 2 (interfaz) | Implementado y probado; usabilidad formal pendiente |
| 3 (validación real) | No cumplido — declarado como limitación |
| 4 (personalización) | Parcialmente cumplido — solo en parámetros, no en modelos ni formatos |
