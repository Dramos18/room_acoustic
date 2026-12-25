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

## 6. Tabla de materiales propuesta, versión 1 (una fuente por material) — 2026-12-24 — SUPERADA por la sección 7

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

## 7. Base de materiales propuesta, versión 2 (mediana de fuentes citadas) — 2026-12-24 — SUPERADA por la sección 8

Reemplaza la tabla de la sección 6 (que usaba una sola fuente por
material). Archivo: `Base_materiales_propuesta.xlsx` (hojas Propuesta,
Valores_por_fuente, Fuentes, Léeme), construido con
`construir_base_materiales.py`; 305 fórmulas, 0 errores.

Fuentes usadas (detalle y enlaces en la hoja Fuentes):
- V08: Vorländer, Auralization (Springer, 2008), anexo de absorción. Se
  confirmó en el código de pyroomacoustics v0.11.1 que su base de
  materiales procede de ese anexo.
- C98: Carrión, Diseño acústico de espacios arquitectónicos (UPC, 1998).
- DK: tabla de absorción de DataKustik / akustik.ua.
- SEN: tabla clásica de Sengpiel.
- OLS: Olson, Music, Physics and Engineering (1967), vía SFU.
- SP17: ensayo ISO 354 de silla (SP Suecia, 2017).
- ASA: Classroom Acoustics for Architects (mobiliario ≈ 5 % del piso).
- FADU: tabla actual del software (secundaria, sin fuente primaria).
- PTB: base del instituto alemán de metrología (más de 2000 registros):
  **pendiente**, descarga bloqueada desde el entorno de trabajo.

Método: para cada material real se reúnen todos los valores publicados
que describen el mismo tipo de superficie; la propuesta es la mediana por
banda (fórmula en la hoja Propuesta). Los duplicados exactos de otra
fuente no se cuentan dos veces. Vidrio, ventana abierta y mesa del docente
se fijan por decisión del equipo (2026-12-24).

### 7.1 Valores propuestos

| Material propuesto | Nombre actual en el software | Unidad | 125 | 250 | 500 | 1000 | 2000 | 4000 | Fuentes en la mediana | Criterio |
|---|---|---|---|---|---|---|---|---|---|---|
| Revoque liso pintado | Revoque de cal y arena | α por m² | 0,020 | 0,020 | 0,020 | 0,030 | 0,040 | 0,045 | 6 | Mediana por banda de las fuentes marcadas «Sí» |
| Revoque rugoso pintado | Revoque rugoso | α por m² | 0,030 | 0,030 | 0,035 | 0,045 | 0,040 | 0,055 | 4 | Mediana por banda de las fuentes marcadas «Sí» |
| Baldosa cerámica | Hormigón rasado o monolítico | α por m² | 0,010 | 0,010 | 0,010 | 0,020 | 0,020 | 0,020 | 3 | Mediana por banda de las fuentes marcadas «Sí» |
| Losa de concreto a la vista (rugosa) | Hormigón rústico | α por m² | 0,020 | 0,030 | 0,030 | 0,030 | 0,040 | 0,070 | 3 | Mediana por banda de las fuentes marcadas «Sí» |
| Losa de concreto liso sin pintar | Hormigón Normal | α por m² | 0,010 | 0,010 | 0,020 | 0,020 | 0,020 | 0,045 | 4 | Mediana por banda de las fuentes marcadas «Sí» |
| Cielorraso de placas de yeso con cámara de aire | Cielorraso de placas de yeso 13 mm + espacio aire | α por m² | 0,200 | 0,120 | 0,080 | 0,060 | 0,050 | 0,050 | 3 | Mediana por banda de las fuentes marcadas «Sí» |
| Vidrio de ventana | Vidrio | α por m² | 0,100 | 0,050 | 0,040 | 0,030 | 0,030 | 0,030 | 1 | Valor fijado por decisión del equipo (2026-12-24) |
| Superficie dura (tablero) | Parquet de madera sobre contrapiso | α por m² | 0,015 | 0,015 | 0,020 | 0,025 | 0,030 | 0,035 | 2 | Mediana por banda de las fuentes marcadas «Sí» |
| Pupitre de concha plástica | Butaca bien tapizada | m² por unidad | 0,030 | 0,040 | 0,050 | 0,060 | 0,060 | 0,060 | 3 | Mediana por banda de las fuentes marcadas «Sí» |
| Ventana abierta | Ventana abierta | α por m² | 1,000 | 1,000 | 1,000 | 1,000 | 1,000 | 1,000 | 1 | Valor fijado por decisión del equipo (2026-12-24) |
| Mesa del docente | Madera compensada sin cámara | Se conserva | 0,050 | 0,060 | 0,060 | 0,100 | 0,100 | 0,100 | 1 | Valor fijado por decisión del equipo (2026-12-24) |

### 7.2 Resultados de los 23 tipos con la base propuesta

Variantes de mobiliario: **P** principal (pupitre, mediana de 3 fuentes),
**I** inferior (silla ensayada ISO 354, sin paleta), **S** superior
(mobiliario = 5 % del piso, ASA). Incluye ventanas abiertas (tipos 1, 3, 9 y
14), ventanas corregidas según el Anexo 3 y D-022. Datos completos por banda
en `modelo_materiales_propuesto.csv`.

| Tipo | V (m³) | Tr MID estudio 2020 | Tr MID software actual corregido | Tr MID P | Tr MID I | Tr MID S | TR 2000 Hz P | %ALCons actual | %ALCons P | %ALCons I | %ALCons S | Nivel P | NTC 4595 P | BB93 P |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 214,14 | 1,81 | 1,22 | 2,18 | 2,34 | 2,11 | 2,08 | 1,50 | 4,53 | 5,02 | 4,37 | Buena | No cumple | No cumple |
| 2 | 141,80 | 1,97 | 1,11 | 3,04 | 3,42 | 2,67 | 2,78 | 1,73 | 12,25 | 14,26 | 9,92 | Pobre | No cumple | No cumple |
| 3 | 205,30 | 1,95 | 1,12 | 2,66 | 2,95 | 2,59 | 2,50 | 1,34 | 6,85 | 7,89 | 6,73 | Regular | No cumple | No cumple |
| 4 | 201,05 | 1,55 | 1,04 | 2,78 | 3,10 | 2,54 | 2,71 | 1,17 | 8,23 | 9,62 | 7,09 | Regular | No cumple | No cumple |
| 5 | 90,44 | 1,29 | 0,76 | 2,28 | 2,62 | 2,32 | 2,17 | 1,38 | 11,74 | 14,16 | 12,55 | Pobre | No cumple | No cumple |
| 6 | 92,34 | 1,32 | 0,87 | 2,40 | 2,69 | 2,31 | 2,30 | 1,75 | 12,88 | 15,13 | 12,38 | Pobre | No cumple | No cumple |
| 7 | 120,10 | 1,66 | 1,06 | 2,65 | 2,92 | 2,41 | 2,57 | 1,98 | 12,41 | 14,25 | 10,54 | Pobre | No cumple | No cumple |
| 8 | 163,58 | 2,15 | 1,42 | 4,41 | 5,02 | 3,89 | 3,65 | 2,78 | 18,29 | 21,11 | 15,43 | Pobre | No cumple | No cumple |
| 9 | 205,30 | 2,26 | 1,65 | 3,37 | 3,63 | 2,93 | 2,96 | 3,07 | 9,63 | 10,56 | 7,70 | Regular | No cumple | No cumple |
| 10 | 219,09 | 1,62 | 1,53 | 3,23 | 3,44 | 2,65 | 3,15 | 2,39 | 10,22 | 11,20 | 7,07 | Regular | No cumple | No cumple |
| 11 | 171,31 | 1,43 | 1,07 | 2,74 | 3,03 | 2,46 | 2,68 | 1,44 | 9,40 | 10,86 | 7,82 | Regular | No cumple | No cumple |
| 12 | 89,09 | 1,28 | 0,66 | 2,14 | 2,51 | 2,29 | 2,04 | 1,05 | 10,52 | 13,05 | 12,44 | Regular | No cumple | No cumple |
| 13 | 127,27 | 1,47 | 0,87 | 2,71 | 3,13 | 2,86 | 2,51 | 1,31 | 11,16 | 13,49 | 12,90 | Regular | No cumple | No cumple |
| 14 | 154,37 | 2,12 | 1,05 | 3,00 | 3,44 | 3,02 | 2,64 | 1,58 | 10,17 | 11,98 | 10,67 | Regular | No cumple | No cumple |
| 15 | 128,11 | 1,92 | 1,36 | 4,16 | 4,72 | 3,67 | 3,34 | 3,20 | 19,65 | 22,47 | 16,71 | Pobre | No cumple | No cumple |
| 16 | 151,11 | 2,11 | 1,52 | 4,35 | 4,84 | 3,75 | 3,63 | 3,34 | 19,60 | 22,17 | 15,77 | Pobre | No cumple | No cumple |
| 17 | 180,62 | 1,49 | 1,49 | 3,04 | 3,22 | 2,48 | 2,96 | 2,74 | 10,94 | 11,89 | 7,44 | Regular | No cumple | No cumple |
| 18 | 100,14 | 1,34 | 1,06 | 2,65 | 2,91 | 2,43 | 2,52 | 2,45 | 14,24 | 16,19 | 12,38 | Pobre | No cumple | No cumple |
| 19 | 117,23 | 1,39 | 1,03 | 2,65 | 2,93 | 2,46 | 2,54 | 1,97 | 12,35 | 14,20 | 10,94 | Pobre | No cumple | No cumple |
| 20 | 152,83 | 1,55 | 1,12 | 2,80 | 3,08 | 2,53 | 2,74 | 1,73 | 11,05 | 12,69 | 9,26 | Regular | No cumple | No cumple |
| 21 | 126,11 | 1,35 | 1,09 | 2,70 | 2,96 | 2,42 | 2,62 | 2,01 | 12,26 | 14,01 | 10,17 | Pobre | No cumple | No cumple |
| 22 | 127,01 | 1,48 | 1,13 | 2,72 | 2,98 | 2,42 | 2,66 | 2,10 | 12,56 | 14,29 | 10,23 | Pobre | No cumple | No cumple |
| 23 | 91,44 | 1,35 | 1,17 | 2,62 | 2,83 | 2,30 | 2,54 | 3,12 | 15,91 | 24,14 | 12,59 | Pobre | No cumple | No cumple |

Resumen:
- P (principal): Tr MID 2,14–4,41 s (promedio 2,93 s); %ALCons 4,53–19,65 %
  (1 Buena, 10 Regular, 12 Pobre).
- I (inferior): Tr MID 2,34–5,02 s (promedio 3,25 s); %ALCons 5,02–24,14 %.
- S (superior): Tr MID 2,11–3,89 s (promedio 2,67 s); %ALCons 4,37–16,71 %.
- Ningún tipo cumple la NTC 4595:2025 ni la BB93 en ninguna variante.
- Frente al estudio de 2020 (Tr MID 1,28–2,26 s), el TR es mayor; frente
  al software actual corregido (0,66–1,65 s), mucho mayor. La diferencia
  principal viene de las sillas (pupitres plásticos, no butacas) y de usar
  coeficientes publicados para superficies duras.

### 7.3 Inconsistencias y decisiones abiertas

- **Vidrio:** las fuentes no coinciden en graves (V08 ventana 0,10 a
  125 Hz; DK vidrio de 4 mm 0,30; Sengpiel ventana 0,35; FADU 0,03). Se
  mantuvo V08 por decisión del equipo. Si se adoptara DK 4 mm, el TR bajaría
  algo en 125–500 Hz.
- **Independencia de fuentes:** V08 y DK coinciden exactamente en varios
  materiales (concreto, baldosa); pueden compartir el mismo origen. La
  mediana no las trata como duplicadas porque son publicaciones distintas,
  pero queda señalado.
- **Pupitre:** ninguna fuente ensaya el pupitre con paleta; la mediana
  combina silla plástica, silla de madera y una silla ensayada.
- **Tablero:** solo 2 fuentes, ambas genéricas (superficie dura).
- **PTB:** falta el contraste con la base más grande disponible.

## 8. Base de materiales v3 (completa, para el software) y criterio de ocupación — 2026-12-24

Supera las secciones 6 y 7. Archivo: `Base_materiales_propuesta.xlsx` (52
materiales, 922 fórmulas, 0 errores), construido con
`construir_base_materiales.py`.

### 8.1 Qué cambia frente a la tabla actual (39 materiales)

- Los 39 materiales actuales se revisaron uno por uno (no solo los 10 que
  usan los 23 tipos): los demás sirven al módulo 1 (aula personalizada).
- **Verificados con otra fuente** (mismo valor publicado): Revoque de cal y
  arena (DK), Ladrillo visto pintado (V08), Hormigón pintado (DK), Hormigón
  rústico (V08, DK), Hormigón rasado (Carrión), Placa de yeso 12 mm (DK).
- **Corregidos o actualizados por mediana:** Alfombra de goma (el 0,03 en
  2000 Hz parece error de transcripción; V08 da 0,10), Hormigón sin pintar,
  Cielorraso 13 mm, Mármol o azulejo, Parquet sobre listones, Madera en
  paneles, Butaca bien tapizada (ahora con unidad m² por butaca), Vidrio
  (decisión del equipo).
- **Duplicado:** «Hormigón normal» = «Hormigón sin pintar». Se propone
  fusionarlos; mientras tanto tienen el mismo valor.
- **Fuente única** (se conservan, marcados): alfombras de lana, cortinas,
  espumas Fonac y Sonex, lanas de vidrio de 14 y 35 kg/m³, parquets,
  revoque rugoso, yeso sobre metal desplegado, ladrillo sin pintar,
  cielorraso 25 mm, madera aglomerada.
- **Nuevos (13):** revoque liso pintado, revoque rugoso pintado, baldosa
  cerámica, bloque de concreto sin acabado, cielo raso de fibra mineral,
  vidrio de 4 mm, puerta de madera maciza, persiana vertical, superficie
  dura (tablero), lana de vidrio 48 kg/m³ de 25 y 50 mm (fabricante
  colombiano), pupitre de concha plástica y persona sentada.
- **Marcas:** Durlock, Fonac y Sonex son productos argentinos y
  estadounidenses; se conservan porque sus datos son de producto, y se
  propone renombrar la placa de yeso sin marca.
- **Valores mayores que 1:** se conservan como dato; se recomienda limitar a
  1,00 en el cálculo (criterio de ISO 11654).

### 8.2 Fuentes colombianas

- **NTC 4595:2025** (ICONTEC, publicada por el MEN): no trae tabla de
  coeficientes. Su numeral 8.4.8 (Tabla 21) fija el TR a 500, 1000 y 2000 Hz
  **con media ocupación**: 0,6 s hasta 283 m³ y 0,7 s de 283 a 566 m³.
- **Fiberglass Colombia** (ficha EDC-019, Serie 700): coeficientes medidos
  (ASTM C423) de su lana de vidrio; se agregaron como materiales.
- No se encontró una base colombiana oficial de coeficientes; las tesis
  colombianas revisadas (Universidad de San Buenaventura) usan la tabla de
  Carrión. Por eso se usan libros de texto y compilaciones internacionales,
  que es la práctica normal: los coeficientes de superficies duras no
  dependen del país.

### 8.3 Hallazgo de criterio: la NTC 4595 se evalúa con media ocupación

Hasta ahora el software y la tesis comparaban el TR del aula **vacía** con
la NTC. La norma pide el TR **con media ocupación**. La BB93, en cambio, se
evalúa con el aula amueblada y desocupada. Propuesta (requiere aprobación
del equipo, porque cambia el criterio de evaluación, no las fórmulas):
- NTC 4595: comparar la variante M (la mitad de los puestos con «Persona
  sentada (estudiante) con su silla»).
- BB93: comparar la variante P (aula vacía).
- %ALCons: reportar ambas (vacía y media ocupación) e indicar cuál se usa.

Valor por persona: V08 (público en sillas de madera, 1 persona por m²):
0,16 0,24 0,56 0,69 0,81 0,78 m². Comprobación con otras dos fuentes: el
promedio 500–2000 Hz (0,69 m²) queda entre el valor de ASA (0,55 m² por
estudiante adulto) y el medido por Hodgson (1994) en aulas reales (de 0,4 a
1,1 m² según la banda).

### 8.4 Tabla completa de la base v3

| # | Material propuesto | Nombre actual | Categoría | Unidad | 125 | 250 | 500 | 1000 | 2000 | 4000 | Fuentes | Acción |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Revoque liso pintado | (nuevo) | Muros | α por m² | 0,020 | 0,020 | 0,020 | 0,030 | 0,040 | 0,045 | 6 | Agregar |
| 2 | Revoque rugoso pintado | (nuevo) | Muros | α por m² | 0,030 | 0,030 | 0,035 | 0,045 | 0,040 | 0,055 | 4 | Agregar |
| 3 | Revoque de cal y arena | Revoque de cal y arena | Muros | α por m² | 0,040 | 0,050 | 0,060 | 0,080 | 0,040 | 0,060 | 1 | Mantener (fuente identificada) |
| 4 | Revoque rugoso | Revoque rugoso | Muros | α por m² | 0,030 | 0,030 | 0,060 | 0,080 | 0,040 | 0,060 | 1 | Mantener (fuente única) |
| 5 | Yeso sobre metal desplegado | Yeso sobre metal desplegado | Muros | α por m² | 0,040 | 0,040 | 0,040 | 0,060 | 0,060 | 0,030 | 1 | Mantener (fuente única) |
| 6 | Ladrillo visto pintado | Ladrillo visto pintado | Muros | α por m² | 0,010 | 0,010 | 0,020 | 0,020 | 0,020 | 0,020 | 1 | Mantener (verificado) |
| 7 | Ladrillo visto sin pintar | Ladrillo visto sin pintar | Muros | α por m² | 0,020 | 0,020 | 0,030 | 0,040 | 0,050 | 0,050 | 1 | Mantener (fuente única) |
| 8 | Bloque de concreto sin acabado | (nuevo) | Muros | α por m² | 0,050 | 0,050 | 0,050 | 0,080 | 0,140 | 0,200 | 1 | Agregar |
| 9 | Hormigón pintado | Hormigón pintado | Muros/techo | α por m² | 0,010 | 0,010 | 0,010 | 0,020 | 0,020 | 0,020 | 1 | Mantener (verificado) |
| 10 | Hormigón sin pintar | Hormigón sin pintar | Muros/techo | α por m² | 0,010 | 0,010 | 0,020 | 0,020 | 0,020 | 0,045 | 4 | Actualizar (mediana) |
| 11 | Hormigón normal | Hormigón normal | Muros/techo | α por m² | 0,010 | 0,010 | 0,020 | 0,020 | 0,020 | 0,045 | 4 | Fusionar con «Hormigón sin pintar» (decisión pendiente) |
| 12 | Hormigón rústico | Hormigón rústico | Muros/techo | α por m² | 0,020 | 0,030 | 0,030 | 0,030 | 0,040 | 0,070 | 3 | Mantener (verificado) |
| 13 | Hormigón rasado o monolítico | Hormigón rasado o monolítico | Pisos | α por m² | 0,020 | 0,020 | 0,020 | 0,030 | 0,040 | 0,040 | 1 | Mantener (verificado) |
| 14 | Cielorraso de placas de yeso 13 mm + espacio aire | Cielorraso de placas de yeso 13 mm + espacio aire | Techos | α por m² | 0,200 | 0,120 | 0,080 | 0,060 | 0,050 | 0,050 | 3 | Actualizar (mediana) |
| 15 | Cielorraso de placas de yeso 25 mm + espacio aire | Cielorraso de placas de yeso 25 mm + espacio aire | Techos | α por m² | 0,100 | 0,080 | 0,050 | 0,050 | 0,040 | 0,040 | 1 | Mantener (fuente única) |
| 16 | Placa de yeso (Durlock) 12 mm a 10 cm | Placa de yeso (Durlock) 12 mm a 10 cm | Muros/techo | α por m² | 0,290 | 0,100 | 0,050 | 0,040 | 0,070 | 0,090 | 1 | Mantener (verificado); renombrar sin marca (propuesta) |
| 17 | Cielo raso de placas de fibra mineral | (nuevo) | Techos | α por m² | 0,490 | 0,530 | 0,530 | 0,750 | 0,920 | 0,990 | 1 | Agregar |
| 18 | Baldosa cerámica | (nuevo) | Pisos | α por m² | 0,010 | 0,010 | 0,010 | 0,020 | 0,020 | 0,020 | 3 | Agregar |
| 19 | Mármol o azulejo | Mármol o azulejo | Pisos/muros | α por m² | 0,010 | 0,010 | 0,010 | 0,020 | 0,020 | 0,020 | 3 | Actualizar (mediana) |
| 20 | Parquet | Parquet | Pisos | α por m² | 0,040 | 0,040 | 0,070 | 0,060 | 0,070 | 0,070 | 1 | Mantener (verificado en orden de magnitud) |
| 21 | Parquet de madera sobre contrapiso | Parquet de madera sobre contrapiso | Pisos | α por m² | 0,020 | 0,030 | 0,040 | 0,050 | 0,050 | 0,050 | 1 | Mantener (fuente única) |
| 22 | Parquet sobre asfalto | Parquet sobre asfalto | Pisos | α por m² | 0,050 | 0,030 | 0,060 | 0,090 | 0,100 | 0,220 | 1 | Mantener (fuente única) |
| 23 | Parquet sobre listones | Parquet sobre listones | Pisos | α por m² | 0,180 | 0,120 | 0,100 | 0,090 | 0,080 | 0,070 | 3 | Actualizar (mediana) |
| 24 | Alfombra de goma 0,5 cm | Alfombra de goma 0,5 cm | Pisos | α por m² | 0,040 | 0,040 | 0,080 | 0,120 | 0,100 | 0,100 | 1 | Corregir 2000 Hz |
| 25 | Alfombra de lana 1,2 kg/m² | Alfombra de lana 1,2 kg/m² | Pisos | α por m² | 0,100 | 0,160 | 0,110 | 0,300 | 0,500 | 0,470 | 1 | Mantener (fuente única) |
| 26 | Alfombra de lana 2,3 kg/m² | Alfombra de lana 2,3 kg/m² | Pisos | α por m² | 0,170 | 0,180 | 0,210 | 0,500 | 0,630 | 0,830 | 1 | Mantener (fuente única) |
| 27 | Vidrio | Vidrio | Aberturas | α por m² | 0,100 | 0,050 | 0,040 | 0,030 | 0,030 | 0,030 | 1 | Actualizar (decisión del equipo) |
| 28 | Vidrio de 4 mm | (nuevo) | Aberturas | α por m² | 0,300 | 0,200 | 0,100 | 0,070 | 0,050 | 0,020 | 1 | Agregar (opción para el módulo 1) |
| 29 | Ventana abierta | Ventana abierta | Aberturas | α por m² | 1,000 | 1,000 | 1,000 | 1,000 | 1,000 | 1,000 | 1 | Mantener (definición) |
| 30 | Puerta de madera maciza | (nuevo) | Aberturas | α por m² | 0,140 | 0,100 | 0,060 | 0,080 | 0,100 | 0,100 | 1 | Agregar |
| 31 | Persiana vertical semiabierta | (nuevo) | Aberturas | α por m² | 0,030 | 0,090 | 0,240 | 0,460 | 0,790 | 0,760 | 1 | Agregar |
| 32 | Superficie dura (tablero) | (nuevo) | Objetos adheridos | α por m² | 0,015 | 0,015 | 0,020 | 0,025 | 0,030 | 0,035 | 2 | Agregar |
| 33 | Madera en paneles (a 5 cm de la pared) | Madera en paneles (a 5 cm de la pared) | Revestimientos | α por m² | 0,285 | 0,240 | 0,210 | 0,160 | 0,125 | 0,085 | 2 | Actualizar (mediana) |
| 34 | Madera aglomerada en panel | Madera aglomerada en panel | Revestimientos | α por m² | 0,470 | 0,520 | 0,500 | 0,550 | 0,580 | 0,600 | 1 | Mantener (fuente única); aclarar descripción |
| 35 | Madera compensada sin cámara | Madera compensada sin cámara | Mobiliario | Se conserva | 0,050 | 0,060 | 0,060 | 0,100 | 0,100 | 0,100 | 1 | Mantener (decisión del equipo) |
| 36 | Lana de vidrio (fieltro 14 kg/m³) 25 mm | Lana de vidrio (fieltro 14 kg/m³) 25 mm | Absorbentes | α por m² | 0,150 | 0,250 | 0,400 | 0,500 | 0,650 | 0,700 | 1 | Mantener (fuente única) |
| 37 | Lana de vidrio (fieltro 14 kg/m³) 50 mm | Lana de vidrio (fieltro 14 kg/m³) 50 mm | Absorbentes | α por m² | 0,250 | 0,450 | 0,700 | 0,800 | 0,850 | 0,850 | 1 | Mantener (fuente única) |
| 38 | Lana de vidrio (panel 35 kg/m³) 25 mm | Lana de vidrio (panel 35 kg/m³) 25 mm | Absorbentes | α por m² | 0,200 | 0,400 | 0,800 | 0,900 | 1,000 | 1,000 | 1 | Mantener (fuente única) |
| 39 | Lana de vidrio (panel 35 kg/m³) 50 mm | Lana de vidrio (panel 35 kg/m³) 50 mm | Absorbentes | α por m² | 0,300 | 0,750 | 1,000 | 1,000 | 1,000 | 1,000 | 1 | Mantener (fuente única) |
| 40 | Lana de vidrio 48 kg/m³ 25 mm (fabricante colombiano) | (nuevo) | Absorbentes | α por m² | 0,060 | 0,250 | 0,620 | 0,910 | 0,990 | 0,980 | 1 | Agregar |
| 41 | Lana de vidrio 48 kg/m³ 50 mm (fabricante colombiano) | (nuevo) | Absorbentes | α por m² | 0,180 | 0,710 | 1,120 | 1,120 | 1,030 | 1,020 | 1 | Agregar |
| 42 | Espuma de poliuretano (Fonac) 35 mm | Espuma de poliuretano (Fonac) 35 mm | Absorbentes | α por m² | 0,110 | 0,140 | 0,360 | 0,820 | 0,900 | 0,970 | 1 | Mantener (fuente única) |
| 43 | Espuma de poliuretano (Fonac) 50 mm | Espuma de poliuretano (Fonac) 50 mm | Absorbentes | α por m² | 0,150 | 0,250 | 0,500 | 0,940 | 0,920 | 0,990 | 1 | Mantener (fuente única) |
| 44 | Espuma de poliuretano (Fonac) 75 mm | Espuma de poliuretano (Fonac) 75 mm | Absorbentes | α por m² | 0,170 | 0,440 | 0,990 | 1,030 | 1,000 | 0,990 | 1 | Mantener (fuente única) |
| 45 | Espuma de poliuretano (Sonex) 35 mm | Espuma de poliuretano (Sonex) 35 mm | Absorbentes | α por m² | 0,060 | 0,200 | 0,450 | 0,710 | 0,950 | 0,890 | 1 | Mantener (fuente única) |
| 46 | Espuma de poliuretano (Sonex) 50 mm | Espuma de poliuretano (Sonex) 50 mm | Absorbentes | α por m² | 0,070 | 0,320 | 0,720 | 0,880 | 0,970 | 1,010 | 1 | Mantener (fuente única) |
| 47 | Espuma de poliuretano (Sonex) 75 mm | Espuma de poliuretano (Sonex) 75 mm | Absorbentes | α por m² | 0,130 | 0,530 | 0,900 | 1,070 | 1,070 | 1,070 | 1 | Mantener (fuente única) |
| 48 | Cortina 338 g/m² | Cortina 338 g/m² | Textiles | α por m² | 0,030 | 0,040 | 0,110 | 0,170 | 0,240 | 0,350 | 1 | Mantener (fuente única; coherente con OLS) |
| 49 | Cortina 475 g/m² fruncida al 50% | Cortina 475 g/m² fruncida al 50% | Textiles | α por m² | 0,070 | 0,310 | 0,490 | 0,750 | 0,700 | 0,600 | 1 | Mantener (fuente única) |
| 50 | Pupitre de concha plástica | (nuevo) | Mobiliario (por unidad) | m² por unidad | 0,030 | 0,040 | 0,050 | 0,060 | 0,060 | 0,060 | 3 | Agregar |
| 51 | Butaca bien tapizada | Butaca bien tapizada | Mobiliario (por unidad) | m² por unidad | 0,245 | 0,330 | 0,400 | 0,440 | 0,420 | 0,400 | 3 | Actualizar (mediana) y declarar unidad |
| 52 | Persona sentada (estudiante) con su silla | (nuevo) | Ocupantes (por unidad) | m² por unidad | 0,160 | 0,240 | 0,560 | 0,690 | 0,810 | 0,780 | 1 | Agregar (para el cálculo con ocupación de la NTC 4595) |

### 8.5 Resultados de los 23 tipos con la base v3

P = aula amueblada vacía (pupitre por mediana); I = límite inferior (silla
ensayada); S = límite superior (mobiliario 5 % del piso); M = media
ocupación (NTC 4595). Detalle por banda en `modelo_materiales_propuesto.csv`.

| Tipo | V (m³) | Límite NTC (s) | Tr MID estudio 2020 | Tr MID software actual | Tr MID P (vacío) | Tr MID I | Tr MID S | Tr MID M (media ocupación) | NTC 4595 (con M) | BB93 (con P) | %ALCons P | %ALCons M | Nivel P | Nivel M |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 214,14 | 0,6 | 1,81 | 1,22 | 2,18 | 2,34 | 2,11 | 1,20 | No cumple | No cumple | 4,53 | 1,19 | Buena | Excelente |
| 2 | 141,80 | 0,6 | 1,97 | 1,11 | 3,04 | 3,42 | 2,67 | 1,36 | No cumple | No cumple | 12,25 | 2,18 | Pobre | Buena |
| 3 | 205,30 | 0,6 | 1,95 | 1,12 | 2,66 | 2,95 | 2,59 | 1,27 | No cumple | No cumple | 6,85 | 1,36 | Regular | Excelente |
| 4 | 201,05 | 0,6 | 1,55 | 1,04 | 2,78 | 3,10 | 2,54 | 1,28 | No cumple | No cumple | 8,23 | 1,45 | Regular | Buena |
| 5 | 90,44 | 0,6 | 1,29 | 0,76 | 2,28 | 2,62 | 2,32 | 0,93 | No cumple | No cumple | 11,74 | 1,64 | Pobre | Buena |
| 6 | 92,34 | 0,6 | 1,32 | 0,87 | 2,40 | 2,69 | 2,31 | 1,09 | No cumple | No cumple | 12,88 | 2,25 | Pobre | Buena |
| 7 | 120,10 | 0,6 | 1,66 | 1,06 | 2,65 | 2,92 | 2,41 | 1,31 | No cumple | No cumple | 12,41 | 2,57 | Pobre | Buena |
| 8 | 163,58 | 0,6 | 2,15 | 1,42 | 4,41 | 5,02 | 3,89 | 1,97 | No cumple | No cumple | 18,29 | 3,63 | Pobre | Buena |
| 9 | 205,30 | 0,6 | 2,26 | 1,65 | 3,37 | 3,63 | 2,93 | 1,92 | No cumple | No cumple | 9,63 | 2,95 | Regular | Buena |
| 10 | 219,09 | 0,6 | 1,62 | 1,53 | 3,23 | 3,44 | 2,65 | 1,92 | No cumple | No cumple | 10,22 | 3,14 | Regular | Buena |
| 11 | 171,31 | 0,6 | 1,43 | 1,07 | 2,74 | 3,03 | 2,46 | 1,30 | No cumple | No cumple | 9,40 | 1,76 | Regular | Buena |
| 12 | 89,09 | 0,6 | 1,28 | 0,66 | 2,14 | 2,51 | 2,29 | 0,81 | No cumple | No cumple | 10,52 | 1,23 | Regular | Excelente |
| 13 | 127,27 | 0,6 | 1,47 | 0,87 | 2,71 | 3,13 | 2,86 | 1,10 | No cumple | No cumple | 11,16 | 1,58 | Regular | Buena |
| 14 | 154,37 | 0,6 | 2,12 | 1,05 | 3,00 | 3,44 | 3,02 | 1,28 | No cumple | No cumple | 10,17 | 1,72 | Regular | Buena |
| 15 | 128,11 | 0,6 | 1,92 | 1,36 | 4,16 | 4,72 | 3,67 | 1,86 | No cumple | No cumple | 19,65 | 4,00 | Pobre | Buena |
| 16 | 151,11 | 0,6 | 2,11 | 1,52 | 4,35 | 4,84 | 3,75 | 2,07 | No cumple | No cumple | 19,60 | 4,37 | Pobre | Buena |
| 17 | 180,62 | 0,6 | 1,49 | 1,49 | 3,04 | 3,22 | 2,48 | 1,84 | No cumple | No cumple | 10,94 | 3,51 | Regular | Buena |
| 18 | 100,14 | 0,6 | 1,34 | 1,06 | 2,65 | 2,91 | 2,43 | 1,31 | No cumple | No cumple | 14,24 | 3,02 | Pobre | Buena |
| 19 | 117,23 | 0,6 | 1,39 | 1,03 | 2,65 | 2,93 | 2,46 | 1,30 | No cumple | No cumple | 12,35 | 2,53 | Pobre | Buena |
| 20 | 152,83 | 0,6 | 1,55 | 1,12 | 2,80 | 3,08 | 2,53 | 1,36 | No cumple | No cumple | 11,05 | 2,18 | Regular | Buena |
| 21 | 126,11 | 0,6 | 1,35 | 1,09 | 2,70 | 2,96 | 2,42 | 1,36 | No cumple | No cumple | 12,26 | 2,62 | Pobre | Buena |
| 22 | 127,01 | 0,6 | 1,48 | 1,13 | 2,72 | 2,98 | 2,42 | 1,37 | No cumple | No cumple | 12,56 | 2,66 | Pobre | Buena |
| 23 | 91,44 | 0,6 | 1,35 | 1,17 | 2,62 | 2,83 | 2,30 | 1,48 | No cumple | No cumple | 15,91 | 4,38 | Pobre | Buena |

Resumen:
- Vacía (P): Tr MID 2,14–4,41 s; %ALCons 4,53–19,65 %; ningún tipo cumple
  la BB93.
- Media ocupación (M): Tr MID 0,81–2,07 s (promedio 1,42 s); %ALCons
  1,19–4,38 % (3 Excelente, 20 Buena); **ningún tipo cumple la NTC 4595**
  (límite 0,6 s), aunque el más cercano queda en 0,81 s.

### 8.6 Advertencia de calibración

Hodgson (1994) midió en aulas reales sin tratamiento un coeficiente medio
global de 0,09, mientras que el modelo P da 0,04–0,06 para superficies duras
y mobiliario. Esto sugiere que las aulas reales absorben algo más que la
suma de coeficientes tabulados (rendijas, luminarias, equipos, objetos) y
que el modelo podría sobrestimar el TR del aula vacía. Solo una medición
ISO 3382-2 lo confirmaría; se declara como limitación.

### 8.7 Decisiones y aclaraciones (2026-12-24, 21:30)

- **Límite a 1,00:** aplicado en la hoja Propuesta (fórmula MIN(1; …)); los
  valores originales de las fuentes se conservan en Valores_por_fuente.
- **Nombres sin marca:** «Placa de yeso 12 mm sobre perfiles, cámara 10 cm»;
  espumas «Espuma acústica de poliuretano tipo A/B» (A = datos del producto
  Fonac, B = datos del producto Sonex; la marca queda solo en la fuente para
  trazabilidad); lanas de vidrio de 48 kg/m³ sin nombre de fabricante.
- **Por qué cada norma se evalúa en su propia condición:** cada norma fija
  su límite para una condición del aula. La NTC 4595:2025 (8.4.8, Tabla 21)
  lo fija con media ocupación; la BB93:2015 lo fija con el aula terminada,
  amueblada y vacía. Evaluar las dos con la misma condición haría más
  exigente una norma de lo que es o más permisiva. Lo correcto es que el
  software calcule el aula vacía y el aula ocupada, y que compare cada norma
  con la condición que ella define.
- **Prueba de robustez frente a la posible sobrestimación:** si en lugar de
  los coeficientes tabulados se usa el coeficiente medio medido por Hodgson
  (1994) en aulas reales sin tratamiento (0,09), el Tr MID queda en 1,23–1,65 s
  vacía (ningún tipo cumple BB93) y 0,62–1,18 s con media ocupación (ningún
  tipo cumple NTC). La conclusión no cambia: los valores exactos tienen
  incertidumbre, el veredicto no.
- **PTB:** la base se descarga como `abstab_wf.zip` desde
  https://www.ptb.de/cms/fileadmin/internet/fachabteilungen/abteilung_1/1.6_schall/1.63/abstab_wf.zip;
  el sitio está bloqueado desde el entorno de trabajo. Pendiente que el
  equipo la descargue y la adjunte para contrastarla.

## 9. Contraste con la base del PTB y evaluación final por norma — 2026-12-24

### 9.1 ¿Tiene lógica la base del PTB?

Sí, como fuente de contraste. Es una compilación del instituto nacional de
metrología de Alemania (archivo `abstab_wf.xls`, 2574 registros en la hoja
selection_table) y cada registro declara su referencia primaria (Harris,
Beranek, Kuttruff, Bobran, Fasold, Lawrence, normas DIN, ensayos de
laboratorio). No se toma como verdad por sí sola, pero permite:
1. **Rastrear la fuente primaria** de valores que teníamos como «fuente
   única»: las alfombras de lana (C. M. Harris), las cortinas de 338 y
   475 g/m² (C. M. Harris), la placa de yeso (C. M. Harris), el concreto
   (Bobran), la puerta de madera (Bobran), las sillas y el público
   (J. Meyer, RAMSETE, Meyer–Kunstmann–Kuttruff). Coinciden exactamente,
   así que esos valores quedan **verificados**.
2. **Confirmar la corrección** de la alfombra de goma (Karlen: 0,10 en
   2000 Hz).
3. **Corregir** valores que se apartaban de las fuentes primarias:
   - Yeso sobre metal desplegado: Harris y Beranek dan 0,14 a 125 Hz
     (absorción de membrana); la tabla actual daba 0,04.
   - Vidrio: cinco fuentes primarias de vidrio sencillo (Harris, Meyer,
     Lawrence, Fasold y DataKustik 4 mm) dan más absorción en graves que el
     valor elegido antes (0,10 a 125 Hz, cuyo origen en el PTB es la base
     RAMSETE). Se adopta la mediana de 6 fuentes: 0,275 0,125 0,090 0,055
     0,035 0,025. **Esto reemplaza la elección anterior del vidrio**; el
     efecto en el Tr MID es pequeño (−0,05 a −0,45 s según el tipo).
   - Ladrillo sin pintar, revoque rugoso, parquet sobre asfalto,
     cielorraso de 13 mm, lanas de vidrio de 48 kg/m³ y espumas tipo B:
     mediana actualizada con los registros del PTB.
4. **Agregar** «Puerta metálica» (RAMSETE, fuente única).

La base v3 queda con 53 materiales y 1199 fórmulas sin errores.

### 9.2 Homologación de la NTC 4595 a aulas universitarias (criterio adoptado)

La NTC 4595 trata de instalaciones escolares; no menciona universidades.
Por analogía de uso (aulas para enseñanza oral con el mismo tipo de
actividad), el trabajo la aplica a las aulas del Bloque H. La BB93 también
es una norma escolar (secundaria). Esta homologación debe declararse en la
tesis como criterio del equipo.

### 9.3 Qué es lo correcto elegir

1. **Modelo oficial:** el de coeficientes tabulados con fuentes citadas
   (base v3). Es el método publicado y trazable. El escenario con el
   coeficiente medido por Hodgson (1994) se reporta solo como análisis de
   sensibilidad, no como resultado oficial, porque usarlo sería ajustar los
   datos sin medir las aulas.
2. **Condición de cada norma:** la NTC 4595 con media ocupación (50 % de los
   puestos con «Persona sentada (estudiante) con su silla»); la BB93 con el
   aula amueblada y vacía. Cada una con su propio límite: NTC 0,6 s (todos
   los tipos tienen menos de 283 m³); BB93 0,8 s.
3. **Criterio de cumplimiento:** el mismo que ya usa el software: deben
   cumplir el Tr MID de Sabine y el de Eyring.

### 9.4 Resultados oficiales propuestos (23 tipos)

| Tipo | V (m³) | Tr MID vacía, Sabine / Eyring (s) | BB93 (≤ 0,8 s) | Tr MID media ocupación, Sabine / Eyring (s) | NTC 4595 (≤ 0,6 s) | %ALCons vacía | %ALCons media ocupación |
|---|---|---|---|---|---|---|---|
| 1 | 214,14 | 2,13 / 2,05 | No cumple | 1,18 / 1,10 | No cumple | 4,49 (Buena) | 1,19 (Excelente) |
| 2 | 141,80 | 2,88 / 2,81 | No cumple | 1,33 / 1,27 | No cumple | 12,03 (Pobre) | 2,17 (Buena) |
| 3 | 205,30 | 2,59 / 2,51 | No cumple | 1,25 / 1,18 | No cumple | 6,79 (Regular) | 1,35 (Excelente) |
| 4 | 201,05 | 2,79 / 2,73 | No cumple | 1,28 / 1,22 | No cumple | 8,69 (Regular) | 1,48 (Buena) |
| 5 | 90,44 | 2,26 / 2,20 | No cumple | 0,93 / 0,87 | No cumple | 12,24 (Pobre) | 1,66 (Buena) |
| 6 | 92,34 | 2,34 / 2,29 | No cumple | 1,08 / 1,02 | No cumple | 13,39 (Pobre) | 2,29 (Buena) |
| 7 | 120,10 | 2,61 / 2,55 | No cumple | 1,30 / 1,24 | No cumple | 13,00 (Pobre) | 2,62 (Buena) |
| 8 | 163,58 | 3,97 / 3,90 | No cumple | 1,88 / 1,81 | No cumple | 18,03 (Pobre) | 3,60 (Buena) |
| 9 | 205,30 | 3,15 / 3,08 | No cumple | 1,85 / 1,77 | No cumple | 9,53 (Regular) | 2,93 (Buena) |
| 10 | 219,09 | 3,24 / 3,18 | No cumple | 1,92 / 1,85 | No cumple | 10,85 (Regular) | 3,24 (Buena) |
| 11 | 171,31 | 2,74 / 2,68 | No cumple | 1,30 / 1,24 | No cumple | 9,92 (Regular) | 1,80 (Buena) |
| 12 | 89,09 | 2,12 / 2,07 | No cumple | 0,80 / 0,75 | No cumple | 10,94 (Regular) | 1,25 (Excelente) |
| 13 | 127,27 | 2,65 / 2,58 | No cumple | 1,09 / 1,02 | No cumple | 11,55 (Pobre) | 1,60 (Buena) |
| 14 | 154,37 | 2,74 / 2,68 | No cumple | 1,23 / 1,16 | No cumple | 10,00 (Regular) | 1,70 (Buena) |
| 15 | 128,11 | 3,86 / 3,80 | No cumple | 1,79 / 1,73 | No cumple | 19,59 (Pobre) | 4,00 (Buena) |
| 16 | 151,11 | 3,80 / 3,73 | No cumple | 1,93 / 1,87 | No cumple | 19,13 (Pobre) | 4,32 (Buena) |
| 17 | 180,62 | 3,05 / 2,98 | No cumple | 1,84 / 1,78 | No cumple | 11,61 (Pobre) | 3,63 (Buena) |
| 18 | 100,14 | 2,61 / 2,55 | No cumple | 1,30 / 1,24 | No cumple | 14,88 (Pobre) | 3,08 (Buena) |
| 19 | 117,23 | 2,61 / 2,55 | No cumple | 1,29 / 1,23 | No cumple | 12,91 (Pobre) | 2,58 (Buena) |
| 20 | 152,83 | 2,73 / 2,67 | No cumple | 1,34 / 1,28 | No cumple | 11,53 (Pobre) | 2,22 (Buena) |
| 21 | 126,11 | 2,66 / 2,60 | No cumple | 1,35 / 1,29 | No cumple | 12,86 (Pobre) | 2,68 (Buena) |
| 22 | 127,01 | 2,66 / 2,60 | No cumple | 1,35 / 1,29 | No cumple | 13,12 (Pobre) | 2,72 (Buena) |
| 23 | 91,44 | 2,53 / 2,47 | No cumple | 1,44 / 1,39 | No cumple | 16,53 (Pobre) | 4,46 (Buena) |

Resumen:
- Aula vacía (BB93): Tr MID 2,12–3,97 s; ningún tipo cumple 0,8 s.
- Media ocupación (NTC 4595): Tr MID 0,80–1,93 s (promedio 1,39 s); ningún
  tipo cumple 0,6 s; el más cercano es el tipo 12 (0,80 / 0,75 s).
- %ALCons a 1,5 m: vacía 4,49–19,59 % (1 Buena, 7 Regular, 15 Pobre);
  media ocupación 1,19–4,46 % (3 Excelente, 20 Buena).
- Sensibilidad (coeficiente medido de Hodgson, 0,09): vacía 1,23–1,65 s,
  media ocupación 0,62–1,18 s; el veredicto no cambia.

### 9.5 Aprobación (2026-12-24, 22:41)

Daniel aprobó el criterio de la sección 9.3 (NTC con media ocupación, BB93
con aula vacía) y la base v3 contrastada con el PTB (D-023). La base del PTB
queda guardada como anexo en `fuentes/PTB_abstab_wf.xls`.
