# Validación de los coeficientes de absorción contra fuentes publicadas

Fecha: 2026-12-24. Estado: **revisión bibliográfica en curso**. No cambia
ningún dato del software (los cambios quedan marcados en el HANDOFF).

Alcance: los 10 materiales que usan los 23 tipos de `Datos/salones.py`
(no los 39 de la tabla): son los únicos que afectan los resultados.

## 1. Fuentes consultadas

| Id | Fuente | Tipo | Enlace |
|---|---|---|---|
| F1 | CARRIÓN ISBERT, A. Diseño acústico de espacios arquitectónicos. Barcelona: Edicions UPC, 1998. Tabla 2.1 (p. 73) y tablas 2.3–2.4 (p. 111, sillas, tomadas de Beranek 1996) | Libro de texto universitario | https://core.ac.uk/download/41821071.pdf |
| F2 | Base de materiales de pyroomacoustics (compilación de valores de literatura; origen atribuido a VORLÄNDER, Auralization, 2008 — POR VALIDAR) | Compilación | https://pyroomacoustics.readthedocs.io/en/latest/pyroomacoustics.materials.database.html |
| F3 | SP Technical Research Institute of Sweden. Informe 6P10120 (2017-01-20): área de absorción por silla, ensayo ISO 354 | Ensayo de laboratorio | https://www.skandiform.se/media/3331/decibel_report.pdf |
| F4 | ISO 20189:2018. Mobiliario y objetos: la absorción de un objeto se expresa como área equivalente por objeto (m²) en bandas de octava | Norma | https://www.iso.org/standard/67230.html |
| F5 | Tabla del estudio base (Rodríguez y Jimeno, 2020, Figura 1, p. 34), tomada de un blog personal | Secundaria | — |

Pendiente de conseguir (biblioteca de la Universidad): BB93 / «Acoustics of
schools: a design guide» (IOA-ANC, 2015) y Long, Architectural Acoustics
(tablas por asiento y por persona).

## 2. Comparación material por material (α por banda: 125, 250, 500, 1000, 2000, 4000 Hz)

| Material (usos en 23 tipos) | Valor en el software | Valor publicado | Dictamen |
|---|---|---|---|
| Hormigón rasado o monolítico (23, piso) | 0,02 0,02 0,02 0,03 0,04 0,04 | F1 «Hormigón macizo»: 0,02 0,02 0,02 0,03 0,04 0,04 | **Coincide exactamente.** Citar F1 |
| Hormigón rústico (3, techo) | 0,02 0,03 0,03 0,03 0,04 0,07 | F2 «Rough concrete»: 0,02 0,03 0,03 0,03 0,04 0,07 | **Coincide exactamente.** Citar F2 |
| Hormigón normal (5, techo) | 0,01 0,01 0,02 0,02 0,02 0,04 | F2 «Smooth unpainted concrete»: 0,01 0,01 0,02 0,02 0,02 0,05; F5 «Hormigón sin pintar»: igual al software | **Coincide** (difiere 0,01 en 4000 Hz) |
| Cielorraso de placas de yeso 13 mm + espacio aire (15, techo) | 0,12 0,10 0,05 0,05 0,05 0,05 | F2 «Plasterboard ceiling, air space»: 0,20 0,15 0,10 0,08 0,04 0,02; «Plasterboard on steel frame»: 0,15 0,10 0,06 0,04 0,04 0,05 | **Coherente** (diferencias ≤ 0,08; en 500–2000 Hz ≤ 0,05) |
| Revoque de cal y arena (80, paredes) | 0,04 0,05 0,06 0,08 0,04 0,06 | F1 «Ladrillo revestido con yeso»: 0,02 0,02 0,02 0,03 0,04 0,04; F2 «Rough lime wash»: 0,02 0,03 0,04 0,05 0,04 0,03; F2 «Stuccoed, rough finish»: 0,03 0,03 0,03 0,04 0,05 0,07 | **Mismo orden de magnitud**, pero el pico en 1000 Hz y la caída en 2000 Hz no aparecen en ninguna fuente. Buscar la fuente primaria; mientras tanto es aceptable |
| Revoque rugoso (12, paredes) | 0,03 0,03 0,06 0,08 0,04 0,06 | Igual que el anterior | Igual que el anterior |
| Vidrio (69, ventanas y puertas) | 0,03 0,02 0,02 0,01 0,07 0,04 | F2 «Glass window»: 0,10 0,05 0,04 0,03 0,03 0,03; «Single glass 3 mm»: 0,08 0,04 0,03 0,03 0,02 0,02; F1: vidrio 4 mm ≈ 0,01 a 125 Hz | **No coincide la forma**: el vidrio de ventana absorbe más en graves y menos en 2000 Hz. Impacto bajo (áreas pequeñas). Proponer F2 «Glass window» |
| Parquet de madera sobre contrapiso (23, como «Tablero») | 0,02 0,03 0,04 0,05 0,05 0,05 | F2 «Audience floor» (madera sobre durmientes): 0,09 0,06 0,05 0,05 0,05 0,04 | Valor razonable, pero **el material no corresponde**: un tablero es melamina o acero esmaltado, no parquet. Revisar con el equipo |
| Madera compensada sin cámara (23, mesa del docente, cantidad 1) | 0,05 0,06 0,06 0,10 0,10 0,10 | F2 «Wood, 16 mm on studs»: 0,18 0,12 0,10 0,09 0,08 0,07 | Valor razonable como α por m², pero se usa como si fuera m² por objeto (cantidad 1). Impacto muy bajo |
| **Butaca bien tapizada (22, sillas, usada como m² por silla)** | 0,15 0,25 0,40 0,45 0,45 0,40 m² por silla | F3, silla sin cojín, ISO 354: 0,04 0,02 0,02 0,03 0,04 0,02 m² por silla; F3, silla con cojín: 0,09 0,07 0,11 0,18 0,18 0,15 m² por silla. F1 (Beranek): butaca de auditorio con tapizado alto, α ≈ 0,72–0,84 **por m² de zona de butacas** (no por silla) | **Es el punto crítico.** Los valores solo son plausibles para una butaca de teatro tapizada. Una silla de aula común absorbe entre 3 y 20 veces menos. Su unidad (m² por silla) no está declarada en la fuente original |
| Escritorios de madera y metal (1, tipo 17) | no existe | — | Decidido: Butaca bien tapizada (HANDOFF punto 2); queda sujeto al punto anterior |

## 3. Sensibilidad: cuánto cambian los resultados según la silla

Mismas superficies; solo cambia la absorción por silla (valores de F3).
Calculado con la hoja de referencia.

| Escenario | Tr MID (s) | %ALCons a 1,5 m | Tipos dentro de BB93 (0,8 s) |
|---|---|---|---|
| Actual: Butaca bien tapizada | 0,66–1,65 | 1,05–3,34 % | 2 |
| Silla sin cojín (F3) | 2,00–3,34 | 6,74–14,94 % | 0 |
| Silla con cojín (F3) | 1,24–2,55 | 3,09–7,67 % | 0 |

Detalle por tipo:

| Tipo | Tr MID actual (butaca 0,45 m²) | Tr MID silla sin cojín | Tr MID silla con cojín | %ALCons actual | %ALCons sin cojín | %ALCons con cojín |
|---|---|---|---|---|---|---|
| 1 | 1,22 | 3,03 | 2,09 | 1,50 | 9,18 | 4,06 |
| 2 | 1,11 | 2,68 | 1,88 | 1,73 | 9,02 | 4,36 |
| 3 | 1,12 | 2,93 | 1,97 | 1,34 | 9,08 | 3,78 |
| 4 | 1,04 | 2,51 | 1,76 | 1,17 | 6,74 | 3,09 |
| 5 | 0,76 | 2,06 | 1,36 | 1,38 | 9,98 | 4,01 |
| 6 | 0,87 | 2,14 | 1,49 | 1,75 | 10,17 | 4,64 |
| 7 | 1,06 | 2,35 | 1,71 | 1,98 | 9,52 | 4,80 |
| 8 | 1,42 | 3,12 | 2,29 | 2,78 | 13,91 | 6,87 |
| 9 | 1,65 | 3,34 | 2,55 | 3,07 | 13,25 | 7,08 |
| 10 | 1,53 | 2,73 | 2,21 | 2,39 | 7,69 | 4,76 |
| 11 | 1,07 | 2,45 | 1,76 | 1,44 | 7,49 | 3,63 |
| 12 | 0,66 | 2,00 | 1,24 | 1,05 | 9,28 | 3,31 |
| 13 | 0,87 | 2,34 | 1,54 | 1,31 | 9,96 | 3,89 |
| 14 | 1,05 | 2,86 | 1,88 | 1,58 | 11,98 | 4,69 |
| 15 | 1,36 | 2,89 | 2,15 | 3,20 | 14,94 | 7,67 |
| 16 | 1,52 | 3,06 | 2,34 | 3,34 | 13,65 | 7,51 |
| 17 | 1,49 | 2,55 | 2,10 | 2,74 | 8,11 | 5,23 |
| 18 | 1,06 | 2,25 | 1,68 | 2,45 | 11,15 | 5,80 |
| 19 | 1,03 | 2,29 | 1,67 | 1,97 | 9,77 | 4,86 |
| 20 | 1,12 | 2,51 | 1,83 | 1,73 | 8,24 | 4,18 |
| 21 | 1,09 | 2,38 | 1,75 | 2,01 | 9,36 | 4,81 |
| 22 | 1,13 | 2,42 | 1,80 | 2,10 | 9,26 | 4,89 |
| 23 | 1,17 | 2,26 | 1,77 | 3,12 | 11,13 | 6,55 |

Lectura: el escenario «silla con cojín» se acerca al TR calculado por el
estudio de 2020 (Tr MID de 1,3 a 2,4 s aprox.). Eso sugiere que la mayor
parte de la diferencia entre ellos y nosotros está en la absorción asignada
a las sillas, no en las paredes, el piso o el techo.

## 4. Conclusión

1. Paredes, piso y techo: los valores del software están respaldados por
   fuentes publicadas (coincidencia exacta en 3 materiales, coherencia en
   los demás). Solo hay que añadir la cita de cada uno.
2. Vidrio: la forma del espectro no coincide con la literatura; el impacto
   es bajo. Se propone cambiarlo con cita.
3. Sillas: el valor actual no es defendible para un aula sin conocer la
   silla real, y es el dato que más pesa (46–73 % de la absorción a
   2000 Hz). Con sillas comunes, ningún tipo cumple BB93 y el %ALCons sube
   a Aceptable o Pobre en varios tipos. **Hay que identificar la silla real
   del Bloque H** (foto, material, si tiene cojín) y tomar su absorción por
   objeto de un ensayo ISO 354 / ISO 20189 de una silla equivalente.
4. Propuesta de fuente de verdad: conservar `Datos/coefs_absorcion.xlsx`
   (regla del CLAUDE.md) y añadir dos columnas: «Fuente» (cita corta) y
   «Unidad» (α por m² o m² por objeto). Ver HANDOFF.

## 4 bis. Silla real identificada (2026-12-24)

Las fotos del Anexo 5 del estudio de 2020 muestran pupitres de concha
plástica con estructura metálica y paleta en todos los pisos. Se adopta para
el escenario según fotos el ensayo ISO 354 de silla rígida sin cojín (F3).
Ver `docs/05_Calidad_y_Validacion/verificacion/ESTUDIO_FOTOGRAFICO_2020.md`.

## 5. Fuentes por conseguir para cerrar

- Ficha técnica o ensayo ISO 354 del fabricante de las sillas del Bloque H,
  si se identifica el modelo.
- IOA-ANC (2015), Acoustics of schools: a design guide, tablas de
  absorción de mobiliario escolar y alumnos.
- Fuente primaria de «Revoque de cal y arena» (la compilación FADU no la
  declara).

## 6. Tabla de materiales propuesta (fuente de verdad del proyecto) — 2026-12-24

Criterio: cada material se describe por lo que se ve en las aulas (fotos
del Anexo 5 del estudio de 2020) y su coeficiente se toma de una fuente
publicada y citable, comparada con al menos otra cuando existe. El estudio
de 2020 se usa como evidencia de lo que hay en las aulas (fotos, conteos,
medidas), no como fuente de coeficientes ni de resultados.

Jerarquía de fuentes usada: (1) ensayo de laboratorio ISO 354 del objeto o
uno equivalente; (2) libro de texto universitario (Carrión 1998); (3)
compilación técnica de literatura (base de pyroomacoustics; su origen
bibliográfico queda POR VALIDAR); (4) guía técnica (ASA). La base del PTB
(Physikalisch-Technische Bundesanstalt, más de 2000 registros) es la fuente
de mayor peso disponible, pero su descarga está bloqueada desde este
entorno: **pendiente descargarla manualmente** y contrastar cada fila.

| Nombre en el software | Descripción real (fotos) | α actual (125–4000 Hz) | α propuesto (125–4000 Hz) | Fuente del valor propuesto |
|---|---|---|---|---|
| revoque de cal y arena | Revoque liso pintado sobre mampostería | 0,04 0,05 0,06 0,08 0,04 0,06 | 0,02 0,02 0,02 0,03 0,04 0,04 | Carrión 1998, Tabla 2.1, «Ladrillo revestido con yeso» |
| revoque rugoso | Revoque rugoso pintado | 0,03 0,03 0,06 0,08 0,04 0,06 | 0,03 0,03 0,03 0,04 0,05 0,07 | pyroomacoustics, «Brick wall, stuccoed with a rough finish» |
| hormigón rasado o monolítico | Baldosa cerámica con juntas de cemento | 0,02 0,02 0,02 0,03 0,04 0,04 | 0,01 0,01 0,01 0,02 0,02 0,02 | pyroomacoustics, «Ceramic tiles with a smooth surface» |
| hormigón rústico | Losa de concreto a la vista, marcas de formaleta | 0,02 0,03 0,03 0,03 0,04 0,07 | 0,02 0,03 0,03 0,03 0,04 0,07 | pyroomacoustics, «Rough concrete» |
| hormigón normal | Losa de concreto liso sin pintar | 0,01 0,01 0,02 0,02 0,02 0,04 | 0,01 0,01 0,02 0,02 0,02 0,05 | pyroomacoustics, «Smooth unpainted concrete» |
| cielorraso de placas de yeso 13 mm + espacio aire | Cielorraso de placas de yeso con cámara de aire | 0,12 0,10 0,05 0,05 0,05 0,05 | 0,20 0,15 0,10 0,08 0,04 0,02 | pyroomacoustics, «Plasterboard ceiling on battens with air space» |
| vidrio | Vidrio de ventana en marco de aluminio | 0,03 0,02 0,02 0,01 0,07 0,04 | 0,10 0,05 0,04 0,03 0,03 0,03 | pyroomacoustics, «Glass window» |
| parquet de madera sobre contrapiso | Tablero de melamina o acrílico (superficie dura) | 0,02 0,03 0,04 0,05 0,05 0,05 | 0,02 0,02 0,03 0,03 0,04 0,05 | pyroomacoustics, «Walls, hard surfaces average» |
| madera compensada sin cámara | Mesa del docente (sin dato por objeto; se conserva el valor actual) | 0,05 0,06 0,06 0,10 0,10 0,10 | 0,05 0,06 0,06 0,10 0,10 0,10 | Valor actual del software (FADU), POR VALIDAR |
| Butaca bien tapizada (sillas) | Pupitre de concha plástica, estructura metálica, paleta | 0,15 0,25 0,40 0,45 0,45 0,40 m²/silla | A: 0,04 0,02 0,02 0,03 0,04 0,02 m²/silla · B: mobiliario total = 5 % del área de piso | A: SP 2017, informe 6P10120 (ISO 354, silla rígida) · B: ASA, Classroom Acoustics for Architects, Anexo E |
| (no existe) | Ventana abierta (tipos 1, 3, 9 y 14) | — (hoy «Vidrio») | 1,00 en todas las bandas | Definición de sabin; Carrión 1998, apartado 2.2.3 |

Dos variantes para el mobiliario, porque no hay ensayo del pupitre exacto:
- **A (ensayo de objeto):** la silla rígida ensayada es la más parecida
  físicamente al pupitre, pero no tiene paleta; probablemente subestima un
  poco la absorción.
- **B (regla de diseño):** la guía ASA estima el mobiliario de un aula en
  un 5 % del área de piso; es genérica (pensada para aulas con mesas).
La realidad debería estar entre las dos. Recomendación: **reportar A como
modelo principal y B como límite de sensibilidad**, y declarar la
incertidumbre.

### 6.1 Resultados con la tabla propuesta (23 tipos)

Incluye además: ventana frontal de 6,2475 m² retirada donde no existe,
tipo 15 sin ventanas, ventanas abiertas con α = 1 en los tipos 1, 3, 9 y 14,
y D-022. Script: `modelo_materiales_propuesto.py`; datos:
`modelo_materiales_propuesto.csv` (incluye el TR por banda).

| Tipo | V (m³) | Tr MID estudio 2020 (s) | Tr MID software actual corregido (s) | Tr MID propuesto A (s) | Tr MID propuesto B (s) | NTC 4595 (A / B) | BB93 (A / B) | %ALCons actual | %ALCons A | %ALCons B | Nivel A | Nivel B |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 214,14 | 1,81 | 1,22 | 2,36 | 2,12 | No cumple / No cumple | No cumple / No cumple | 1,50 | 4,45 | 3,90 | Buena | Buena |
| 2 | 141,80 | 1,97 | 1,11 | 3,46 | 2,68 | No cumple / No cumple | No cumple / No cumple | 1,73 | 12,16 | 8,68 | Pobre | Regular |
| 3 | 205,30 | 1,95 | 1,12 | 2,98 | 2,60 | No cumple / No cumple | No cumple / No cumple | 1,34 | 6,78 | 5,85 | Regular | Regular |
| 4 | 201,05 | 1,55 | 1,04 | 2,89 | 2,41 | No cumple / No cumple | No cumple / No cumple | 1,17 | 11,01 | 7,95 | Regular | Regular |
| 5 | 90,44 | 1,29 | 0,76 | 2,45 | 2,20 | No cumple / No cumple | No cumple / No cumple | 1,38 | 15,72 | 13,84 | Pobre | Pobre |
| 6 | 92,34 | 1,32 | 0,87 | 2,52 | 2,19 | No cumple / No cumple | No cumple / No cumple | 1,75 | 16,88 | 13,67 | Pobre | Pobre |
| 7 | 120,10 | 1,66 | 1,06 | 2,73 | 2,28 | No cumple / No cumple | No cumple / No cumple | 1,98 | 16,12 | 11,72 | Pobre | Pobre |
| 8 | 163,58 | 2,15 | 1,42 | 4,99 | 3,88 | No cumple / No cumple | No cumple / No cumple | 2,78 | 20,94 | 15,32 | Pobre | Pobre |
| 9 | 205,30 | 2,26 | 1,65 | 3,62 | 2,93 | No cumple / No cumple | No cumple / No cumple | 3,07 | 10,50 | 7,67 | Regular | Regular |
| 10 | 219,09 | 1,62 | 1,53 | 3,21 | 2,52 | No cumple / No cumple | No cumple / No cumple | 2,39 | 12,93 | 7,93 | Pobre | Regular |
| 11 | 171,31 | 1,43 | 1,07 | 2,83 | 2,33 | No cumple / No cumple | No cumple / No cumple | 1,44 | 12,43 | 8,76 | Pobre | Regular |
| 12 | 89,09 | 1,28 | 0,66 | 2,35 | 2,17 | No cumple / No cumple | No cumple / No cumple | 1,05 | 14,44 | 13,73 | Pobre | Pobre |
| 13 | 127,27 | 1,47 | 0,87 | 2,94 | 2,72 | No cumple / No cumple | No cumple / No cumple | 1,31 | 14,75 | 14,07 | Pobre | Pobre |
| 14 | 154,37 | 2,12 | 1,05 | 3,43 | 3,01 | No cumple / No cumple | No cumple / No cumple | 1,58 | 11,91 | 10,61 | Pobre | Regular |
| 15 | 128,11 | 1,92 | 1,36 | 4,69 | 3,66 | No cumple / No cumple | No cumple / No cumple | 3,20 | 22,26 | 16,58 | Pobre | Pobre |
| 16 | 151,11 | 2,11 | 1,52 | 4,82 | 3,73 | No cumple / No cumple | No cumple / No cumple | 3,34 | 21,97 | 15,66 | Pobre | Pobre |
| 17 | 180,62 | 1,49 | 1,49 | 3,00 | 2,35 | No cumple / No cumple | No cumple / No cumple | 2,74 | 13,71 | 8,33 | Pobre | Regular |
| 18 | 100,14 | 1,34 | 1,06 | 2,72 | 2,30 | No cumple / No cumple | No cumple / No cumple | 2,45 | 18,10 | 13,64 | Pobre | Pobre |
| 19 | 117,23 | 1,39 | 1,03 | 2,74 | 2,33 | No cumple / No cumple | No cumple / No cumple | 1,97 | 15,91 | 12,10 | Pobre | Pobre |
| 20 | 152,83 | 1,55 | 1,12 | 2,89 | 2,40 | No cumple / No cumple | No cumple / No cumple | 1,73 | 14,42 | 10,33 | Pobre | Regular |
| 21 | 126,11 | 1,35 | 1,09 | 2,77 | 2,29 | No cumple / No cumple | No cumple / No cumple | 2,01 | 15,91 | 11,32 | Pobre | Regular |
| 22 | 127,01 | 1,48 | 1,13 | 2,79 | 2,30 | No cumple / No cumple | No cumple / No cumple | 2,10 | 16,24 | 11,39 | Pobre | Regular |
| 23 | 91,44 | 1,35 | 1,17 | 2,64 | 2,18 | No cumple / No cumple | No cumple / No cumple | 3,12 | 25,61 | 13,91 | Mala | Pobre |

Resumen:
- Variante A: Tr MID 2,35–4,99 s (promedio 3,12 s); %ALCons 4,45–25,61 %
  (1 Buena, 3 Regular, 18 Pobre, 1 Mala).
- Variante B: Tr MID 2,12–3,88 s (promedio 2,59 s); %ALCons 3,90–16,58 %
  (1 Buena, 11 Regular, 11 Pobre).
- En ninguna variante un tipo cumple la NTC 4595:2025 ni la BB93.

### 6.2 Dato de entrada más sensible después de las sillas: ventanas abiertas

Solo el estudio de 2020 dice cuáles ventanas están abiertas. Si se tratan
como cerradas, el Tr MID sube mucho (variante A): tipo 1 de 2,36 a 4,06 s;
tipo 3 de 2,98 a 3,93 s; tipo 9 de 3,62 a 5,38 s; tipo 14 de 3,43 a 4,44 s.
Debe verificarse en sitio qué ventanas permanecen abiertas en uso normal.

### 6.3 Qué tan creíbles son estos valores

- Son predicciones con Sabine y Eyring, que suponen campo difuso. En aulas
  muy duras, con la absorción concentrada en piso o techo, el modelo es
  menos exacto; la diferencia solo se puede medir (ISO 3382-2).
- No se incluyen absorción del aire (despreciable en estos volúmenes), las
  rejillas de las puertas (sin medida), los equipos de cómputo ni personas
  (cálculo de aula amueblada y desocupada).
- Aun con la variante más favorable (B), los TR son 3 a 6 veces el límite
  de la NTC. La conclusión cualitativa (aulas reverberantes que no cumplen)
  es robusta frente a la incertidumbre de los datos.

### 6.4 Diferencias con el trabajo original (para el capítulo 8)

| Aspecto | Estudio de 2020 | Este trabajo | Motivo |
|---|---|---|---|
| Distancia crítica | 0,14·√(Q/R) aplicada (0,02–0,03 m) | 0,14·√(Q·R) (0,4–1,2 m según modelo) | Error de aplicación en el estudio; su propia fórmula escrita es la correcta |
| Coeficiente medio | 0,20–0,25 estimado | ᾱ = A(2000)/S calculado | Coherencia con la absorción del propio cálculo |
| Coeficientes de materiales | Tabla de un blog personal, incompleta | Fuentes citadas (sección 6) | Trazabilidad |
| Sillas | No declarado | Pupitre plástico con dato por objeto (A) y regla ASA (B) | Fotos del propio estudio |
| Piso | Hormigón rasado | Baldosa cerámica | Fotos; efecto acústico pequeño |
| Ventanas | Anexo 3 | Anexo 3, corrigiendo errores de transcripción del software | Ver ESTUDIO_FOTOGRAFICO_2020.md |
| Resultado TR | Tr MID 1,28–2,26 s | 2,35–4,99 s (A) / 2,12–3,88 s (B) | Coeficientes y mobiliario |
| Resultado %ALCons | 13–24 % (por el error de Dc) | 4,45–25,61 % (A) / 3,90–16,58 % (B) | Dc corregido y TR distinto |
