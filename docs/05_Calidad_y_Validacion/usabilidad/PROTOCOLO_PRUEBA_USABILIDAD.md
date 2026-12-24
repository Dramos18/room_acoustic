# Protocolo de la prueba de usabilidad — Room Acoustic

Preparado el 2026-12-24 para la Tabla 5 del documento (prueba de usabilidad)
y el numeral 8.2.4.4. Registro de datos y cálculo del SUS:
`Registro_prueba_usabilidad.xlsx` (esta carpeta).

## 1. Objetivo

Comprobar si una persona sin formación en acústica puede usar el software
para las tres tareas principales (RNF-01) y medir su percepción de
facilidad de uso. Es una prueba formativa: busca problemas de la interfaz
para corregirlos, no demostrar una propiedad estadística.

## 2. Cuándo aplicarla

Después de las correcciones del software marcadas en el HANDOFF
(2026-12-24, puntos 1 a 5) y con la versión que se entregará. Si después se
cambia la interfaz, hay que repetirla.

## 3. Participantes

- **Cinco personas** sin formación en acústica, por ejemplo tres estudiantes
  y dos docentes de la Universidad del Atlántico. Con cinco participantes se
  detecta la mayor parte de los problemas de usabilidad de una interfaz
  (Nielsen y Landauer, 1993).
- No deben haber visto el software antes ni haber participado en su
  desarrollo.
- Participación voluntaria y anónima (se identifican como P1 a P5). Antes de
  empezar se les lee el consentimiento (apartado 9).

## 4. Materiales

- Computador con el software instalado (anotar sistema operativo y versión).
- Cronómetro (el del celular sirve).
- Tarjeta de datos de la tarea 1 (apartado 6), impresa.
- Formato de observación y cuestionario SUS (apartados 7 y 8), impresos, o
  llenar directamente el Excel de registro.
- Un observador que no ayuda salvo que el participante se bloquee más de
  dos minutos (eso se registra como «con ayuda»).

## 5. Procedimiento (unos 20 minutos por persona)

1. Leer el consentimiento y la introducción: «Vamos a evaluar el programa,
   no a usted. Piense en voz alta mientras lo usa. Si se bloquea, puede
   pedir ayuda».
2. Abrir el software en la pantalla de inicio.
3. Entregar cada tarea por escrito, una a la vez. Iniciar el cronómetro al
   terminar de leerla y detenerlo cuando la persona diga que terminó o
   cuando se cumpla el criterio de éxito.
4. Registrar para cada tarea: resultado (sin ayuda, con ayuda o no
   completó), tiempo en segundos, número de errores (acciones equivocadas
   que la persona tuvo que deshacer) y observaciones.
5. Al final, el participante responde el cuestionario SUS solo.
6. Preguntar: «¿Qué fue lo más difícil? ¿Qué cambiaría?» y anotar.

## 6. Tareas

**T1. Evaluar un aula nueva.** «Con los datos de esta tarjeta, calcule el
tiempo de reverberación del aula y diga si cumple el criterio de referencia
y cuál es su inteligibilidad a 1,5 m».

Tarjeta de datos:

| Dato | Valor |
|---|---|
| Dimensiones | Largo 8,0 m; ancho 6,0 m; altura 3,0 m |
| Piso | Hormigón rasado o monolítico |
| Techo | Cielorraso de placas de yeso 13 mm + espacio aire |
| Paredes (las cuatro) | Revoque de cal y arena |
| Objeto adherido | Puerta de vidrio de 1,70 m² en la pared frontal |
| Mobiliario | 30 sillas, material «Butaca bien tapizada» |
| Inteligibilidad | Activarla, distancia 1,5 m |

Éxito: llega a la pantalla de resultados con esos datos y lee en voz alta
el veredicto y el nivel de inteligibilidad.

**T2. Consultar un tipo de salón.** «Busque en la base de datos el salón de
las aulas 209 y 210 del Bloque H y diga si está dentro o fuera del criterio
de la NTC 4595:2025».

Éxito: elige el tipo 4, inicia el análisis y lee el veredicto de la NTC.

**T3. Exportar el reporte.** «Guarde el reporte en PDF del análisis anterior
en el escritorio con el nombre "aula_209"».

Éxito: el archivo existe en el escritorio y se abre.

## 7. Datos que se registran

Por participante y tarea: resultado, tiempo, errores y observaciones (hoja
«Tareas» del Excel). Datos generales del participante sin nombre (hoja
«Participantes»).

## 8. Cuestionario SUS

Se usa la escala de usabilidad del sistema (System Usability Scale, SUS) de
Brooke (1996): diez afirmaciones que se responden de 1 (totalmente en
desacuerdo) a 5 (totalmente de acuerdo). El Excel calcula el puntaje de 0 a
100. Los ítems en español están en la hoja «SUS»; son una traducción del
equipo (POR VALIDAR si se adopta una versión en español publicada). Para
interpretar el puntaje se puede citar Bangor, Kortum y Miller (2008).

## 9. Consentimiento (leer antes de empezar)

«Esta prueba hace parte del trabajo de grado "Software para evaluar la
acústica en aulas". Dura unos 20 minutos. Usted usará el programa y
responderá un cuestionario corto. No se graba su voz ni su imagen y su
nombre no aparecerá en el documento. Puede retirarse en cualquier momento.
¿Acepta participar?»

## 10. Criterio de aceptación (PROPUESTO, aprobar antes de la prueba)

- Cada tarea la completan sin ayuda al menos 4 de los 5 participantes
  (80 %).
- Puntaje SUS medio de al menos 68.

Si no se cumple, se corrigen los problemas observados y se documentan en
8.2.4.4; no hace falta repetir la prueba completa salvo que el cambio sea
grande.

## 11. Cómo se reporta en el documento (8.2.4.4)

Una tabla con, por tarea: participantes que la completaron sin ayuda, con
ayuda y sin completarla, tiempo medio y errores medios; el puntaje SUS medio
y su rango; y los problemas encontrados con la corrección aplicada. Todo
sale de la hoja «Resumen» del Excel.

## 12. Referencias para la bibliografía (agregar al documento si se usan)

- NIELSEN, Jakob y LANDAUER, Thomas K. A mathematical model of the finding
  of usability problems. En: Proceedings of the INTERACT '93 and CHI '93
  Conference on Human Factors in Computing Systems. Ámsterdam: ACM, 1993.
  p. 206-213.
- BROOKE, John. SUS: a "quick and dirty" usability scale. En: JORDAN, P. W.,
  et al. (eds.). Usability evaluation in industry. Londres: Taylor &
  Francis, 1996. p. 189-194.
- BANGOR, Aaron; KORTUM, Philip T. y MILLER, James T. An empirical
  evaluation of the System Usability Scale. En: International Journal of
  Human-Computer Interaction. 2008, vol. 24, nro. 6, p. 574-594.

(POR VALIDAR: comprobar los datos de edición antes de pasarlos a la
bibliografía con formato NTC 1486.)
