# Decisions

## D-001 — Un solo repositorio

Se mantiene el repositorio actual como fuente de verdad del software.

**Estado:** Aprobada.

## D-002 — GitHub como fuente de coordinación

El equipo usará GitHub para sincronizar código y documentación técnica.

**Estado:** Aprobada.

## D-003 — Word como documento académico principal

El Word más reciente es la fuente académica vigente.

**Estado:** Aprobada.

## D-004 — Preservar nombres de identificadores

Los nombres existentes se conservarán por defecto para mantener
trazabilidad entre archivos.

Un renombramiento solo se realizará si aporta una mejora clara y se
actualizan todas las referencias.

**Estado:** Aprobada.

## D-005 — Excel + diccionarios

Se mantiene inicialmente la solución híbrida: - Excel para
coeficientes; - diccionarios Python para aulas.

Una migración requiere análisis previo.

**Estado:** Aprobada.

## D-006 — PySide6

La aplicación actual utiliza PySide6/Qt6.

No se regresará a PyQt5.

**Estado:** Aprobada.

## D-007 — Peutz/%ALCons

El modelo actual de inteligibilidad se conserva mientras no exista una
decisión académica para cambiarlo.

**Estado:** Aprobada.

## D-008 — Refactorización progresiva

No se hará un “big bang refactor”. Primero se caracterizará el
comportamiento mediante pruebas y luego se refactorizará por módulos.

**Estado:** Aprobada.

## D-009 — Rama principal

El equipo históricamente trabaja con `master` y ha configurado `main` en
GitHub. El estado efectivo del default branch debe verificarse antes de
establecer políticas automáticas.

**Estado:** Pendiente de verificación.

## D-010 — Claude Code como agente de implementación

Para editar archivos localmente y ver los cambios inmediatamente en el
proyecto, se recomienda Claude Code local/desktop conectado al
repositorio local. El uso web de Claude Code es complementario y trabaja
con ramas/sesiones en la nube.

**Estado:** Aprobada como estrategia de trabajo.

## D-011 — Ajustes de interfaz por código, no regenerando los `.ui`

Los ajustes visuales de 2026-09-13/18 se aplican en los controladores de
`Vista/` (`setStyleSheet`, tamaños, `sizePolicy`, alineación) y no editando
`.ui` ni regenerando los `.py`: `pyside6-uic` 6.11.2 (este entorno) frente a
6.5.2 (con el que se generaron) añade ruido de versión, y los `.py` ya
difieren de sus `.ui` en líneas previas. Excepción: la eliminación de una
declaración `box-shadow` inválida en `vistaGraficaRT.ui`/`.py` (una línea
por archivo, a mano y en sincronía).

**Estado:** Aprobada. `POR VALIDAR` si se prefiere absorber el ruido y
regenerar en una máquina con Qt Designer funcional.

## D-012 — Estilos, colores y tamaños de texto centralizados

`Recursos/estilos/estilo.py` (componentes QSS), `paleta.py` y `tipografia.py`
son la fuente única. Antes de crear un estilo, color o tamaño se busca ahí.

**Estado:** Aprobada.

## D-013 — Regla de iconos

Un icono se reutiliza solo si realmente representa la acción o entidad. Si no
existe uno adecuado no se pone otro para llenar el espacio: se documenta en
`docs/04_Interfaz_y_Recursos/RESOURCES.md` y el equipo proporciona el recurso. Preferencia por
iconografía mínima, coherente y funcional.

**Estado:** Aprobada.

## D-014 — Sin emojis en la interfaz

No se usan emojis como parte de la identidad visual; se usan iconos de
`Recursos/iconos/` o solo texto. Los prefijos `⚠` de texto del formulario RT
se mantienen por ahora (el formulario es la referencia).

**Estado:** Aprobada.

## D-015 — Estructura de la pantalla de resultados de RT

Un único bloque "Tiempo de Reverberación" (veredicto, Tr MID, tabla,
conclusión) y un bloque independiente de "Inteligibilidad del Habla". El
gráfico se centra verticalmente respecto al contenido. Matiz conocido: si el
panel es más alto que la ventana (p. ej. 1366×768) el gráfico queda
desplazado hacia abajo en la primera pantalla; alternativa documentada en
`docs/06_Historial_y_Decisiones/CHANGELOG.md`.

**Estado:** Aprobada (el matiz queda a criterio del equipo).

## D-016 — Mover y redimensionar la ventana: bloque separado

`VentanaConBarra` (frameless) mueve con `move()`, que no funciona en Wayland,
y no tiene redimensionado. Se implementará como bloque propio con
`startSystemMove()`/`startSystemResize()`; diagnóstico en `docs/06_Historial_y_Decisiones/CHANGELOG.md`
(2026-09-18). Incluye corregir el estado inicial de `maximizado`.

**Estado:** Implementada (2026-10-11) en `Vista/ventanaBarraTitulo.py`
(commits `e1adca8`, `13efea8`): mover, redimensionar y maximizar/restaurar
vía `startSystemMove()`/`startSystemResize()`, estado de maximizado leído
con `isMaximized()` (ya no un flag propio), y cursor de redimensión al
pasar por el borde.

## D-017 — Feedback al guardar el reporte PDF

`ReportePDF.reporte_tiempo_reverberacion` no informa éxito ni error (el de
inteligibilidad sí). Propuesta en `docs/06_Historial_y_Decisiones/CHANGELOG.md` (2026-09-18); requiere
aprobar el cambio de firma de esa función.

**Estado:** Implementada (2026-10-11) en `Datos/utils/reportePDF.py`. El
cuerpo de `reporte_tiempo_reverberacion` (usada por M1 y M3 vía
`VentanaGraficaRT`) quedó envuelto en `try/except`, con el mismo
`QMessageBox` de éxito/error que ya tenía `reporte_inteligibiliad` (M2). No
hizo falta cambiar la firma del método. Detalle en `docs/06_Historial_y_Decisiones/CHANGELOG.md`.

## D-018 — Sistema visual único para los reportes PDF

Todos los reportes usan un mismo encabezado (`_header`, logo blanco `logoBN.png`,
título, subtítulo y fecha en líneas separadas), pie, jerarquía de títulos, ancho
útil de 468 pt, tablas sin truncar por caracteres y bloque `_bloque_alcons`
compartido. Se retira la marca de agua del flujo (la función se conserva sin
uso). La escala de %ALCONS del PDF tiene 6 niveles idénticos a
`AlconsCalculator.evaluar_alcons`. Solo presentación: sin cambios en fórmulas,
resultados, estructuras de datos ni firmas. Detalle en `docs/03_Modulos_y_Requisitos/REPORTS.md`.

**Estado:** Implementada; pendiente de revisión visual del equipo.

*Nota (2026-10-11):* los 6 niveles de %ALCons que menciona este párrafo
seguían siendo, en el momento de esta decisión (UX-07), los umbrales
heredados (1,4/5/11,4/24,4/47). Esta decisión queda como el antecedente
histórico del sistema visual del PDF; los umbrales numéricos de la escala
los fija ahora D-019, que la sustituye en ese punto específico sin alterar
nada más de lo descrito aquí.

## D-019 — Criterio operativo de clasificación del %ALCons (6 categorías)

El equipo aprobó como **criterio operativo del proyecto** una clasificación
cualitativa de %ALCons de 6 categorías, documentada en detalle en
`docs/02_Modelo_Acustico_y_Datos/ALCONS_CLASSIFICATION_REVIEW.md`:

```
0 % ≤ x ≤ 1,4 %      → Excelente
1,4 % < x ≤ 4,8 %    → Buena
4,8 % < x ≤ 11,4 %   → Regular
11,4 % < x ≤ 24,2 %  → Pobre
24,2 % < x ≤ 46,5 %  → Mala
x > 46,5 %           → Crítico
```

Es una **decisión metodológica del proyecto**, no una transcripción literal
de la fuente bibliográfica consultada (Duran Uron et al., 2025, citando a su
vez a Carrión Carranza y Carrión, 2001), que publica 5 categorías con
intervalos no contiguos entre sí y sin categoría para valores superiores a
46,5 %. Los 5 límites superiores de cada categoría (1,4 / 4,8 / 11,4 / 24,2 /
46,5) sí coinciden con los que publica esa fuente; el equipo decidió (a)
asignar los valores intermedios que la fuente deja sin especificar a la
categoría inmediatamente siguiente, y (b) añadir "Crítico" como **extensión
operativa propia del proyecto** para x > 46,5 %, sin atribuirla a la fuente.

Esta clasificación **reemplazó** (2026-10-11) los umbrales anteriormente
activos en `Modelo/alcons2.py::evaluar_alcons` y
`Datos/utils/reportePDF.py::NIVELES_ALCONS` (1,4 / 5 / 11,4 / 24,4 / 47),
cuyo origen no estaba documentado en el repositorio (ver
`docs/02_Modelo_Acustico_y_Datos/ALCONS_CLASSIFICATION_REVIEW.md` §11).

**Implementación.** `Modelo/alcons2.py::evaluar_alcons` y
`Datos/utils/reportePDF.py::NIVELES_ALCONS` usan ya los 6 niveles de esta
decisión (mismos nombres, mismos umbrales, misma inclusión del límite
superior). El panel estático "Escala %ALCons" del formulario de
Inteligibilidad (`frame_escala`) se corrigió por código en
`Vista/ventInteligibilidad.py` (sin tocar el `.ui`, mismo criterio que D-011)
para mostrar las mismas 6 categorías, incluyendo un bloque nuevo para
"Crítico" que antes no existía ahí. Solo cambió la clasificación: las
fórmulas de Peutz, el cálculo numérico del %ALCons, la distancia crítica,
RT60 (Sabine/Eyring) y el diseño visual del PDF no se modificaron (verificado
contra los 23 salones del Bloque H).

**Esta decisión es el criterio operativo vigente del software.** No implica
que la redacción académica definitiva de la tesis esté cerrada — la
documentación académica formal se revisará en un bloque posterior,
independiente de este.

**Estado:** Aprobada e **implementada** (código, PDF, interfaz del
formulario de Inteligibilidad). Pendiente: revisión y cierre de la
documentación académica definitiva de la tesis (fuera de este bloque).


## D-020 — Criterio de transición del modelo de Peutz: 3.16 · Dc

El criterio de transición entre los dos tramos del cálculo de %ALCons se fija en **3.16 · Dc**:

- Si r ≤ 3.16 · Dc, se utiliza la expresión de campo directo/reverberante definida en `Modelo/alcons2.py::calcular_alcons`.
- Si r > 3.16 · Dc, se utiliza la expresión `%ALCons = 9 · TR`.

**Fundamento de la decisión.** El código activo ya implementa 3.16. La revisión bibliográfica registrada en `docs/02_Modelo_Acustico_y_Datos/ALCONS_CLASSIFICATION_REVIEW.md` §3 identifica el mismo umbral en el artículo académico de 2025 localizado para el proyecto, que lo presenta como parte del modelo de Peutz a través de una referencia secundaria. El documento académico Word del proyecto consignaba 3.5 · Dc; para la versión del software aquí documentada, el equipo confirma 3.16 · Dc y deberá actualizar el manuscrito para evitar describir un comportamiento distinto al implementado.

**Alcance.** Esta decisión confirma el umbral de transición; no cambia ni vuelve a validar experimentalmente las ecuaciones, los parámetros ni la distancia crítica. La distancia crítica que utiliza el flujo activo sigue siendo `Dc = 0.21 · sqrt(V / TR_2000Hz)`, llamada desde `generar_reporte()`. La expresión `0.14 · sqrt(Q · R)` permanece definida en `calcular_distancia_critica()`, pero su llamada está comentada y no forma parte del flujo activo. No se declaran equivalentes ambas expresiones.

**Consecuencias documentales.**
- `docs/02_Modelo_Acustico_y_Datos/ACOUSTIC_MODEL.md` identifica el umbral y distingue la Dc activa de la alternativa no utilizada.
- `docs/08_Alineacion_Academica/ACADEMIC_ALIGNMENT.md` deja de tratar 3.16 frente a 3.5 como una decisión técnica pendiente y registra la actualización requerida del Word.
- `docs/05_Calidad_y_Validacion/SOFTWARE_VALIDATION.md` mantiene pendiente la validación matemática/experimental independiente y la verificación de las ecuaciones de Dc y R en sus fuentes primarias.

**Estado:** Criterio de implementación confirmado por el equipo (2026-11-27). Revisión bibliográfica primaria y validación experimental: pendientes.


## D-021 — Criterios de referencia del Tr MID: NTC 4595:2025 (principal) y BB93 (comparación)

El veredicto del tiempo de reverberación deja de depender solo de la BB93
(Tr MID ≤ 0,8 s) y pasa a usar dos criterios de referencia, implementados en
`Modelo/criteriosRT.py`:

| Criterio | Rol | Límite del Tr MID (500, 1000 y 2000 Hz) | Condición de la norma |
|---|---|---|---|
| NTC 4595:2025 (ICONTEC), numeral 8.4.8, Tabla 21 | Principal | ≤ 0,6 s si V ≤ 283 m³; ≤ 0,7 s si 283 < V ≤ 566 m³; sin requisito si V > 566 m³ | Media ocupación. La norma cita ANSI/ASA S12.60:2010, Parte 1 |
| BB93 (Department for Education, Reino Unido, V17 de febrero de 2015), Tabla 6 | Comparación | ≤ 0,8 s (aula, sala de seminario; edificación nueva) | Amoblado y desocupado |

Regla de evaluación (sin cambios respecto al criterio anterior): el salón
queda dentro de un criterio solo si el Tr MID de Sabine y el de Eyring no
superan el límite. Si la NTC no fija requisito (V > 566 m³), el veredicto
principal usa la BB93.

**Fundamento.** La NTC 4595:2025 es la norma colombiana vigente (ratificada
por el Consejo Directivo de ICONTEC el 2025-11-19) y fija el límite según el
volumen del aula. La BB93 se conserva como comparación por continuidad con
el estudio de 2020 del Bloque H (Rodríguez y Jimeno), que la usó como
criterio. Ninguna de las dos normas aplica formalmente a la educación
superior: la NTC 4595:2025 cubre instalaciones escolares de preescolar,
básica y media (numeral 1.1), y la BB93 excluye universidades e instituciones
de educación superior, aunque indica que muchas de sus especificaciones son
deseables y pueden usarse como guía (secciones 0.3.5 y 0.3.6). Por eso el
software y el documento usan "criterio de referencia" y "dentro / fuera del
criterio", y no "cumplimiento normativo".

**Alcance.** No cambia ningún cálculo: Sabine, Eyring, %ALCons, Dc y los
datos de los 23 salones quedan iguales (verificado contra `master`). Cambian
la comparación y su presentación: gráfica (línea NTC según volumen + línea
BB93), pantalla de resultados de RT, reporte PDF (página 3), guía del campo
TR del formulario de Inteligibilidad (ajuste por código, criterio D-011) y
página de Ayuda de RT. `calcular_resultados()` añade las claves `volumen` y
`criterios_rt`; ningún consumidor existente depende de su ausencia.

**Efecto sobre el Bloque H.** Los 23 tipos de salón tienen V ≤ 283 m³
(límite NTC 0,6 s). Con la NTC ninguno queda dentro del criterio; con la BB93
quedan dentro los tipos 5 y 12. Esto coincide con la conclusión del estudio
de 2020 (ningún salón con tiempo de reverberación óptimo).

**Pendiente.** La condición de ocupación del cálculo depende de los datos
ingresados (algunos salones de la base usan "Área de audiencia ocupada" en el
piso); la comparación con condiciones distintas de ocupación queda declarada
como limitación. Validación experimental: pendiente, como en D-019/D-020.

**Estado:** Aprobada por el equipo (2026-12-04) e implementada.


## D-022 — Distancia crítica del modelo de Peutz y origen del ᾱ de R (APROBADA, pendiente de implementación)

**Contexto.** Durante la redacción del Marco Referencial (2026-12-05/07) se
contrastó el código con la fuente adoptada en el documento de grado
(Carrión Isbert, *Diseño acústico de espacios arquitectónicos*, Edicions UPC,
1998, p. 61 y 68) y con Bistafa y Bradley (JAES 48(6), 2000):

- Carrión define la distancia crítica como `Dc = 0,14 · √(Q · R)` y fija la
  frontera entre los dos tramos de %ALCons en `r = 3,16 · Dc` (√10, punto en
  que el campo directo cae 10 dB por debajo del reverberante), con Q = 2 y
  TR a 2 kHz.
- La expresión `0,21 · √(V / TR)` corresponde en Peutz a la **distancia
  límite** (que ya incluye el factor ≈ 3,16 sobre la distancia crítica), no a
  la distancia crítica.
- `Modelo/alcons2.py::generar_reporte()` usa `calcular_dc(V, TR2000) =
  0,21 · √(V/TR)` y `calcular_alcons()` la multiplica otra vez por 3,16. El
  factor queda aplicado dos veces. `calcular_distancia_critica(Q, R) =
  0,14 · √(Q·R)` existe pero su llamada está comentada.
- `R` se calcula con un ᾱ fijo tomado de `Datos/salones.py`
  (`inteligibilidad['coeficiente_medio']`, p. ej. 0,24), no con el
  ᾱ = A/S que el propio programa obtiene en el cálculo de RT.

**Impacto numérico verificado (script de comparación, 23 salones, r = 1,5 m,
Q = 2, TR a 2000 Hz de Sabine).** Umbral del software (3,16 · 0,21√(V/TR)):
5,39–9,32 m. Umbral de Carrión (3,16 · 0,14√(Q·R)): 2,10–3,80 m. En los 23
salones r = 1,5 m queda por debajo de ambos umbrales, de modo que **todos los
%ALCons reportados son idénticos** con cualquiera de las dos formulaciones
(1,03 %–9,35 %). La diferencia aparecería con distancias de oyente mayores
(entre ≈ 2,1 m y ≈ 9 m, según el salón), donde el software subestimaría el
paso al tramo `9 · TR`.

**Propuesta (requiere decisión del equipo antes de tocar el código).**
1. Opción A (recomendada, coherente con el documento de grado): activar
   `calcular_distancia_critica(Q, R)` en `generar_reporte()` y mantener el
   umbral `3.16 · Dc` (D-020). `calcular_dc()` queda sin uso o se documenta
   como distancia límite.
2. Opción B: conservar `0,21 · √(V/TR)` pero tratarla como distancia límite
   y comparar `r` contra ella sin multiplicar por 3,16.
3. En ambos casos, decidir si R usa el ᾱ fijo de `salones.py` o ᾱ = A/S del
   cálculo de RT (más coherente con el resto del modelo). Registrar el cambio
   como modificación matemática (CLAUDE.md §5–6), con prueba de regresión
   sobre los 23 salones y explicación en el reporte.

**Alcance de esta entrada.** Solo documentación. No se modificó código en la
sesión académica. El documento de grado (6.1.5) ya describe la Opción A.

**Decisión del equipo (2026-12-07).**
1. Se adopta la Opción A: `Dc = 0,14 · √(Q · R)` con Q = 2 y frontera
   `r ≤ 3,16 · Dc`.
2. ᾱ de R = A(2000) / S_total del propio salón (misma banda que el %ALCons).
   Se deja de usar `inteligibilidad['coeficiente_medio']` para R.
3. Verificación previa (cálculo reproducible fuera del código): con ᾱ = A/S,
   3,16 · Dc mínimo en los 23 tipos ≈ 2,09 m > 1,5 m (tipo 1: ᾱ ≈ 0,124,
   3,16 · Dc ≈ 3,6 m). Los %ALCons actuales no cambian.

**Estado:** APROBADA — pendiente de implementación y prueba de regresión
desde Claude Code (ver HANDOFF 2026-12-07, puntos 1 y 2).



## D-023 — Base de materiales con fuentes y condición de evaluación por norma (APROBADA 2026-12-24, pendiente de implementación)

**Contexto.** La tabla `Datos/coefs_absorcion.xlsx` (39 materiales) venía de
una compilación secundaria sin fuente primaria. Las fotos del Anexo 5 del
estudio de 2020 mostraron pupitres de concha plástica (no butacas
tapizadas), piso de baldosa cerámica y paredes de revoque pintado. La NTC
4595:2025 (numeral 8.4.8, Tabla 21) fija el TR con media ocupación, y la
BB93:2015 lo evalúa con el aula terminada, amueblada y vacía.

**Decisión (Daniel, 2026-12-24).**
1. Base de materiales oficial: `docs/02_Modelo_Acustico_y_Datos/Base_materiales_propuesta.xlsx`
   (v3, 53 materiales, 13 fuentes catalogadas, valor por mediana de fuentes
   publicadas, contrastada con la base del PTB). α limitado a 1,00. Nombres
   sin marcas comerciales.
2. NTC 4595:2025 se evalúa con media ocupación (50 % de los puestos con
   «Persona sentada (estudiante) con su silla», editable por el usuario);
   BB93 con el aula amueblada y vacía. Ambos Tr MID (Sabine y Eyring) deben
   cumplir el límite. La NTC se aplica por analogía a aulas universitarias.
3. Modelo oficial: coeficientes tabulados con fuente; el escenario con el
   coeficiente medido por Hodgson (1994) es solo análisis de sensibilidad.
4. Fuente de respaldo guardada como anexo:
   `docs/02_Modelo_Acustico_y_Datos/fuentes/PTB_abstab_wf.xls` (el PTB
   permite descargar y usar los datos libremente).

**Impacto esperado (VALIDACION_COEFICIENTES.md, 9.4).** Vacía: Tr MID
2,12–3,97 s (ningún tipo cumple BB93). Media ocupación: 0,80–1,93 s (ningún
tipo cumple NTC 0,6 s). %ALCons a 1,5 m con media ocupación: 1,19–4,46 %.

**Estado:** APROBADA — pendiente de implementación en Claude Code (HANDOFF,
«PENDIENTE DE SOFTWARE: materiales con fuente», puntos 1–7).
