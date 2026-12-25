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
