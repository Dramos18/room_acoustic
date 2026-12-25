# Contraste con el estudio base (Rodríguez y Jimeno, 2020)

Fecha: 2026-12-24. Estado: **verificado matemáticamente** (cálculo
reproducible con los datos publicados en el estudio). Nada de esto es
validación experimental.

Fuente: `Academico/Documento Base - Evaluacion de las condiciones acusticas.pdf`,
secciones 9.1 (TR por tipo), 9.2 (%ALCons por tipo), p. 34 (Figura 1,
tabla de coeficientes) y p. 39 (fórmulas de Peutz).

## 1. Conclusión corta

1. **Fórmula de la distancia crítica: el estudio tiene un error y nosotros
   no.** El estudio escribe Dc = 0,14·√(Q·R) (p. 39), pero en los 23 tipos
   el valor publicado coincide con 0,14·√(Q/R): divide en lugar de
   multiplicar. Por eso obtiene Dc de 0,019–0,030 m, ve que r = 1,5 m supera
   3,16·Dc y usa %ALCons = 9·TR (campo lejano). Con su propia fórmula bien
   aplicada y **sus propios datos**, Dc queda entre 0,61 y 0,90 m, el umbral
   3,16·Dc entre 1,9 y 2,8 m, r = 1,5 m cae en campo cercano y el %ALCons
   pasa de 13,05–24,12 % (Pobre) a 3,44–9,46 % (Buena o Aceptable).
   Su conclusión sobre inteligibilidad no se sostiene por error de cálculo,
   no por los datos.
2. **Coeficiente medio: el estudio no es coherente con su propio TR.**
   Escribe ᾱ = 0,20–0,25 («estimado sumando los coeficientes», sección
   10.4.2). Pero su propio TR implica ᾱ = 0,161·V/(TR·S) = 0,053–0,079.
   Ese ᾱ inflado también infla R. Este error no cambia el %ALCons a 1,5 m
   (sigue en campo cercano), pero sí R y Dc.
3. **Datos de entrada (TR): los dos cálculos difieren y el del estudio no se
   puede reproducir con lo publicado.** Su TR a 2000 Hz es mayor que el
   nuestro en los 23 tipos (1,45–2,68 s frente a 0,64–1,67 s). Causas
   identificadas o probables:
   - La tabla de coeficientes publicada (Figura 1, tomada de un blog
     personal) no contiene varios de los materiales que el estudio dice
     usar (butacas o sillas, hormigón rústico, cielorraso de yeso). La
     fuente real de esos coeficientes no está documentada.
   - El estudio no publica el cálculo superficie por superficie ni dice qué
     coeficiente asignó a las sillas; no se puede saber si las incluyó.
   - La superficie total difiere en los tipos 1 (293,04 frente a
     232,74 m²), 7 (141,70 frente a 162,37 m²) y 11 (231,38 frente a
     220,80 m²); el volumen del tipo 4 difiere (197,52 frente a
     201,05 m³). Los demás coinciden o difieren unos 2 m² (puerta o
     ventana contadas aparte).
   Nuestro cálculo sí es reproducible (hoja de referencia, 5060 fórmulas).
4. **Punto débil de nuestro cálculo (declararlo en el capítulo 8):** las
   sillas aportan entre el 46 % y el 73 % de la absorción a 2000 Hz en
   nuestro modelo, con «Butaca bien tapizada». El tipo real de silla del
   Bloque H es desconocido (POR VALIDAR). Si las sillas reales absorben
   menos, nuestro TR sube y se acerca al del estudio. Es el dato de entrada
   que más pesa y el primero a confirmar.
5. **Quién tiene la razón sobre el aula real:** ninguno de los dos cálculos
   la demuestra. Las dimensiones, áreas y número de sillas del estudio sí se
   midieron en sitio (datos reales, que el software reutiliza); el TR, en
   cambio, se calculó con Sabine y Eyring (sección 9.1), no se midió. Sin
   medición acústica in situ (ISO 3382-2) no hay TR real con qué comparar.
   La diferencia de TR se explica sobre todo por la absorción asignada a
   las sillas (ver `docs/02_Modelo_Acustico_y_Datos/VALIDACION_COEFICIENTES.md`). Lo que sí se puede afirmar: en la fórmula, el software es
   correcto y el estudio no; en los datos de entrada, el software es
   trazable y el estudio no lo es.

## 2. Tabla completa (23 tipos)

«Nuestro» = hoja de referencia con las correcciones del HANDOFF (puntos 1, 2
y 5). «Correcto con sus datos» = sus V, S y TR con Dc = 0,14·√(Q·R),
R = S·ᾱ/(1−ᾱ) y ᾱ = 0,161·V/(TR·S), Q = 2, r = 1,5 m.

| Tipo | V estudio / nuestro (m³) | S estudio / nuestro (m²) | TR 2000 Hz Sabine estudio / nuestro (s) | ᾱ escrito por el estudio | ᾱ que sale de su propio TR | Dc publicado (m) | 0,14·√(Q/R) con su R | Dc correcto con sus datos (m) | %ALCons publicado (9·TR) | %ALCons correcto con sus datos | %ALCons nuestro |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 214,14 / 214,14 | 293,04 / 232,74 | 1,89 / 1,19 | 0,24 | 0,062 | 0,019 | 0,019 | 0,87 | 17,01 | 3,75 | 1,5 |
| 2 | 141,8 / 141,8 | 192,35 / 190,41 | 2,15 / 1,04 | 0,24 | 0,055 | 0,024 | 0,024 | 0,66 | 19,35 | 7,33 | 1,73 |
| 3 | 205,3 / 205,3 | 229,96 / 228,02 | 2,13 / 1,1 | 0,24 | 0,067 | 0,022 | 0,022 | 0,81 | 19,17 | 4,97 | 1,34 |
| 4 | 197,52 / 201,05 | 249,17 / 250,4 | 1,75 / 1,02 | 0,25 | 0,073 | 0,02 | 0,02 | 0,88 | 15,75 | 3,49 | 1,17 |
| 5 | 90,44 / 90,44 | 132,67 / 130,73 | 1,46 / 0,74 | 0,25 | 0,075 | 0,028 | 0,028 | 0,65 | 13,14 | 5,3 | 1,38 |
| 6 | 92,34 / 92,34 | 135,29 / 133,35 | 1,5 / 0,85 | 0,25 | 0,073 | 0,027 | 0,027 | 0,65 | 13,5 | 5,48 | 1,75 |
| 7 | 120,1 / 120,1 | 141,7 / 162,37 | 1,88 / 1,03 | 0,25 | 0,073 | 0,027 | 0,027 | 0,66 | 16,92 | 6,62 | 1,98 |
| 8 | 163,58 / 163,58 | 190,62 / 188,69 | 2,57 / 1,42 | 0,22 | 0,054 | 0,025 | 0,025 | 0,65 | 23,13 | 9,08 | 2,78 |
| 9 | 205,3 / 205,3 | 229,95 / 228,02 | 2,68 / 1,67 | 0,22 | 0,054 | 0,023 | 0,023 | 0,71 | 24,12 | 7,87 | 3,07 |
| 10 | 219,09 / 219,09 | 264,15 / 262,21 | 1,83 / 1,52 | 0,25 | 0,073 | 0,02 | 0,02 | 0,9 | 16,47 | 3,44 | 2,39 |
| 11 | 171,31 / 171,31 | 231,38 / 220,8 | 1,62 / 1,05 | 0,25 | 0,074 | 0,021 | 0,021 | 0,85 | 14,58 | 3,45 | 1,44 |
| 12 | 89,09 / 89,09 | 131,91 / 129,97 | 1,45 / 0,64 | 0,25 | 0,075 | 0,028 | 0,028 | 0,65 | 13,05 | 5,31 | 1,05 |
| 13 | 127,27 / 127,27 | 159,0 / 157,07 | 1,68 / 0,86 | 0,25 | 0,077 | 0,025 | 0,025 | 0,72 | 15,12 | 4,99 | 1,31 |
| 14 | 154,37 / 154,37 | 185,87 / 183,92 | 2,54 / 1,04 | 0,22 | 0,053 | 0,026 | 0,026 | 0,64 | 22,86 | 9,4 | 1,58 |
| 15 | 128,11 / 128,11 | 161,11 / 159,17 | 2,29 / 1,35 | 0,2 | 0,056 | 0,03 | 0,03 | 0,61 | 20,61 | 9,21 | 3,2 |
| 16 | 151,11 / 151,11 | 183,29 / 181,35 | 2,52 / 1,5 | 0,22 | 0,053 | 0,026 | 0,026 | 0,63 | 22,68 | 9,46 | 3,34 |
| 17 | 180,62 / 180,62 | 234,79 / 232,86 | 1,69 / 1,48 | 0,25 | 0,073 | 0,021 | 0,021 | 0,85 | 15,21 | 3,56 | 2,74 |
| 18 | 100,14 / 100,14 | 140,85 / 138,91 | 1,53 / 1,04 | 0,25 | 0,075 | 0,027 | 0,027 | 0,67 | 13,77 | 5,26 | 2,45 |
| 19 | 117,23 / 117,23 | 161,17 / 159,24 | 1,58 / 1,01 | 0,25 | 0,074 | 0,025 | 0,025 | 0,71 | 14,22 | 4,79 | 1,97 |
| 20 | 152,83 / 152,83 | 197,57 / 195,63 | 1,76 / 1,08 | 0,25 | 0,071 | 0,023 | 0,023 | 0,77 | 15,84 | 4,56 | 1,73 |
| 21 | 126,11 / 126,11 | 167,13 / 168,8 | 1,53 / 1,06 | 0,25 | 0,079 | 0,025 | 0,025 | 0,75 | 13,77 | 4,18 | 2,01 |
| 22 | 127,01 / 127,01 | 171,44 / 169,5 | 1,67 / 1,09 | 0,25 | 0,071 | 0,024 | 0,024 | 0,72 | 15,03 | 4,94 | 2,1 |
| 23 | 91,44 / 91,44 | 134,1 / 132,17 | 1,53 / 1,13 | 0,25 | 0,072 | 0,028 | 0,028 | 0,64 | 13,77 | 5,76 | 3,12 |

## 3. Cómo usarlo en el capítulo 8

- En 8.3 (discusión), explicar las diferencias en este orden: (a) error de
  aplicación de Dc en el estudio, con su efecto en el %ALCons; (b) ᾱ
  incoherente con su TR; (c) diferencias de datos de entrada no
  reproducibles; (d) limitación propia: el tipo de silla.
- Redactarlo con respeto al trabajo anterior: «al reproducir el cálculo con
  los datos publicados se encontró…», sin calificativos.
- No modificar objetivos ni la frase de «mediciones reales» de la
  Introducción (decisión pendiente del equipo).
