# Estudio fotográfico del Bloque H (Anexo 5 del estudio de 2020) contra los datos del software

Fecha: 2026-12-24. Estado: **verificado con evidencia documental** (fotos y
Anexo 3 del estudio base). No es medición acústica. No cambia el software;
las correcciones quedan marcadas en el HANDOFF.

Fuente: `Academico/Documento Base - Evaluacion de las condiciones acusticas.pdf`,
Anexo 3 (pp. 167–173, cuadro de hallazgos medidos en sitio) y Anexo 5
(pp. 178–196, fotografías por piso). Las fotos están rotuladas por piso, no
por aula, así que la asignación a un tipo concreto no siempre es posible.

## 1. Lo que muestran las fotos, elemento por elemento

| Elemento | Evidencia (página) | Lo que se ve | Cómo está en el software | Dictamen |
|---|---|---|---|---|
| Sillas | 178, 180, 181, 184, 189, 192, 193 | En los cinco pisos: **pupitres de concha plástica** (polipropileno azul o negro), estructura de tubo metálico y paleta de escritura laminada. Ninguna silla tapizada. | «Butaca bien tapizada», 0,45 m² por silla a 1–2 kHz | **Error de dato** (el más importante) |
| Piso | 180, 181, 184, 189, 193 | **Baldosa cerámica roja** (tipo gres) con juntas de cemento; en algunas aulas del quinto piso, baldosa oscura | «Hormigón rasado o monolítico» | Material mal nombrado; acústicamente equivalente (superficie dura, α ≈ 0,01–0,04). Impacto bajo |
| Paredes | 178, 188, 189 | Revoque pintado de blanco; textura rugosa en el primer piso | «Revoque de cal y arena» / «Revoque rugoso» | Coherente |
| Techo | 182, 187, 190, 194 | Dos tipos: losa de concreto a la vista con marcas de formaleta (segundo, tercero y cuarto piso) y cielorraso liso de placas (tercero a quinto piso) | «Hormigón rústico», «Hormigón normal», «Cielorraso de placas de yeso» | Coherente en tipo; no se puede asignar foto por foto a cada aula |
| Ventanas | 179, 183, 185, 186, 191, 195 | Franjas de vidrio con marco de aluminio; rejas en el primer piso; persianas verticales o enrollables en el cuarto y quinto piso | «Vidrio» | Coherente; persianas no modeladas (impacto bajo) |
| Ventanas abiertas | Anexo 3 y sección 8 del estudio | Tipos 1, 3, 9 (y 14 según Anexo 3) tienen una ventana abierta con ventiladores | Modeladas como «Vidrio» (α ≈ 0,07) | **Error de modelado**: una abertura absorbe todo (α = 1, «Ventana abierta» ya existe en la tabla) |
| Segunda ventana (6,2475 m²) | Anexo 3 | En los tipos con aire acondicionado, el Anexo 3 escribe «AA» en lugar de una segunda ventana: ese vano lo ocupa el equipo (se ve en p. 184). El tipo 15 tiene «0 ventanas» y el 16 una sola | 19 tipos tienen una ventana frontal de 6,2475 m², que es exactamente la ventana abierta del tipo 1 (101–104) | **Error de copia** en `salones.py` |
| Puertas | 181, 185, 191, 196 | Marco de aluminio, panel superior de vidrio o acrílico y **rejilla metálica de ventilación** en la parte inferior | «Vidrio», 1,697 m² | La rejilla es en parte abertura; sin medida de su área libre. POR VALIDAR |
| Equipos | 178, 192, 193 | Algunas aulas del primer y quinto piso son salas de cómputo (mesas con computadores) | Solo sillas y una mesa | Limitación declarada; los equipos son superficies duras (impacto bajo en absorción) |
| Mesa del docente | 181, 184, 193 | Mesa de tablero aglomerado o laminado con patas metálicas | «Madera compensada sin cámara», cantidad 1 | Coherente en material; unidad dudosa (impacto muy bajo) |

Número de sillas por tipo: coincide con el Anexo 3 en los 23 tipos.

Otras inconsistencias del propio estudio (no del software):
- Tipo 2 (105–106): el Anexo 3 da una ventana de 14,47 × 2,92 m (42,25 m²)
  en una pared de 9,57 m; el software usa 13,05 m² (= 4,47 × 2,92), que
  parece la corrección de un error de digitación. POR VALIDAR.
- Tipo 13 (401 y 404): el texto dice «una ventana abierta y una cerrada, sin
  aire acondicionado», pero el Anexo 3 marca «AA». Se siguió el Anexo 3.

## 2. Escenario «según fotos» (cálculo reproducible)

Script: `escenario_fotos_2020.py` (resultado en `escenario_fotos_2020.csv`).
Parte de la hoja de referencia y cambia solo:
1. silla: área por silla de un ensayo ISO 354 de silla rígida sin cojín
   (SP 2017): 0,04 0,02 0,02 0,03 0,04 0,02 m² (es una silla de concha, no
   un pupitre con paleta; es la mejor aproximación publicada encontrada);
2. ventana frontal de 6,2475 m² reemplazada por pared en los tipos «AA»/«No»,
   y sin ventanas en el tipo 15;
3. ventana abierta con α = 1 en los tipos 1, 3, 9 y 14.

| Tipo | Tr MID modelo actual corregido (s) | Tr MID según fotos (s) | Tr MID estudio 2020 (s) | %ALCons modelo actual | %ALCons según fotos | Nivel según fotos | BB93 según fotos |
|---|---|---|---|---|---|---|---|
| 1 | 1,22 | 1,98 | 1,81 | 1,5 | 4,09 | Buena | Fuera |
| 2 | 1,11 | 2,63 | 1,97 | 1,73 | 9,39 | Regular | Fuera |
| 3 | 1,12 | 2,37 | 1,95 | 1,34 | 6,09 | Regular | Fuera |
| 4 | 1,04 | 2,48 | 1,55 | 1,17 | 6,93 | Regular | Fuera |
| 5 | 0,76 | 2,02 | 1,29 | 1,38 | 10,52 | Regular | Fuera |
| 6 | 0,87 | 2,09 | 1,32 | 1,75 | 10,71 | Regular | Fuera |
| 7 | 1,06 | 2,30 | 1,66 | 1,98 | 9,95 | Regular | Fuera |
| 8 | 1,42 | 3,07 | 2,15 | 2,78 | 14,56 | Pobre | Fuera |
| 9 | 1,65 | 2,57 | 2,26 | 3,07 | 7,89 | Regular | Fuera |
| 10 | 1,53 | 2,70 | 1,62 | 2,39 | 7,92 | Regular | Fuera |
| 11 | 1,07 | 2,42 | 1,43 | 1,44 | 7,74 | Regular | Fuera |
| 12 | 0,66 | 1,96 | 1,28 | 1,05 | 9,76 | Regular | Fuera |
| 13 | 0,87 | 2,30 | 1,47 | 1,31 | 10,40 | Regular | Fuera |
| 14 | 1,05 | 2,41 | 2,12 | 1,58 | 8,62 | Regular | Fuera |
| 15 | 1,36 | 2,77 | 1,92 | 3,2 | 17,06 | Pobre | Fuera |
| 16 | 1,52 | 3,00 | 2,11 | 3,34 | 14,31 | Pobre | Fuera |
| 17 | 1,49 | 2,52 | 1,49 | 2,74 | 8,39 | Regular | Fuera |
| 18 | 1,06 | 2,20 | 1,34 | 2,45 | 11,75 | Pobre | Fuera |
| 19 | 1,03 | 2,25 | 1,39 | 1,97 | 10,22 | Regular | Fuera |
| 20 | 1,12 | 2,47 | 1,55 | 1,73 | 8,55 | Regular | Fuera |
| 21 | 1,09 | 2,34 | 1,35 | 2,01 | 9,77 | Regular | Fuera |
| 22 | 1,13 | 2,37 | 1,48 | 2,1 | 9,66 | Regular | Fuera |
| 23 | 1,17 | 2,21 | 1,35 | 3,12 | 11,75 | Pobre | Fuera |

Resumen: con lo que muestran las fotos, el Tr MID queda entre 1,96 y
3,07 s (promedio 2,41 s); ningún tipo cumple la NTC 4595 ni la BB93; el
%ALCons a 1,5 m queda entre 4,09 % y 17,06 % (1 Buena, 17 Regular,
5 Pobre). El estudio de 2020 calculó entre 1,28 y 2,26 s (promedio 1,65 s).

## 3. Conclusiones

1. **El modelo actual del software está del lado optimista.** La butaca
   tapizada no existe en el Bloque H; con pupitres de plástico el TR casi
   se duplica y la inteligibilidad baja de Excelente/Buena a Regular/Pobre.
2. **El Anexo 3 del estudio es la única fuente de geometría disponible**
   (medidas tomadas por personas, con errores propios ya detectados, por
   ejemplo en el tipo 2); se usa a falta de otra, y conviene verificar en
   sitio lo que más pesa (ventanas abiertas). `salones.py` se aparta de él en las ventanas (copia de
   6,2475 m² en 19 tipos, ventanas abiertas como vidrio, tipo 15 sin
   ventanas). Hay que corregirlo.
3. El escenario según fotos da un TR mayor que el del estudio de 2020. El
   estudio no publica qué absorción asignó a las sillas, así que esa
   diferencia no se puede explicar del todo; es coherente con que hayan
   usado algún valor intermedio.
4. Las conclusiones cualitativas del estudio de 2020 (las aulas no cumplen
   y son reverberantes) **se confirman**; lo que no se confirma es su
   %ALCons (error de Dc, ver `CONTRASTE_ESTUDIO_2020.md`).
5. Incertidumbre que queda: el área de absorción exacta del pupitre (con
   paleta) y el área libre de las rejillas de las puertas. Solo una
   medición en sitio (ISO 3382-2) o un ensayo del pupitre (ISO 354) la
   cierra; para el trabajo de grado basta declararla como limitación.

> Nota (2026-12-24, más tarde): el «escenario según fotos» de este documento
> conserva los coeficientes de paredes, piso y techo del software. El modelo
> que se propone adoptar está en
> `docs/02_Modelo_Acustico_y_Datos/VALIDACION_COEFICIENTES.md`, sección 6,
> con todos los coeficientes citados.
