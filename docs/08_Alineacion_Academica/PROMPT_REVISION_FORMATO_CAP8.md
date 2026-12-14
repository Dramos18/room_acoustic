# Prompt para la sesión de Emanuel: diseño y formato del capítulo 8

Preparado el 2026-12-14 desde la sesión de Daniel, después de revisar el
capítulo 8 reescrito por la sesión de Emanuel. Copiar el bloque siguiente
en el Claude de Emanuel.

---

```text
Retoma el trabajo de grado Room Acoustic. Antes de editar, haz `git pull` de la
rama feat/criterios-tr-ntc4595 y lee: CLAUDE.md, docs/00_General/HANDOFF.md
(sección "Revisión del capítulo 8 desde la sesión de Daniel"),
docs/08_Alineacion_Academica/ACADEMIC_STANDARDS.md (§4 títulos y §7 tablas y
figuras), PROTOCOLO_FORMATO_FINAL.md y tu BITACORA_SESION_ACADEMICA.md.

Contexto: la sesión de Daniel revisó tu capítulo 8. El contenido está bien y se
verificó contra el código (fechas, 70 archivos del primer commit, funciones de
la Tabla 9, 8 pruebas, volúmenes 89,1–219,1 m³, rangos de 3,16·Dc y TR de los
tipos 8, 9, 14, 15 y 16). Daniel dejó estas sugerencias encima de las tuyas:
- "Tabla 21 de la NTC 4595:2025" → "NTC 4595:2025 según el volumen del aula"
  (chocaba con nuestra Tabla 21).
- Títulos de 4.º nivel en mayúscula inicial: Arquitectura del sistema, Diseño de
  la interfaz gráfica, Flujo de navegación del sistema, Fichas técnicas de los
  módulos.
- Títulos de las Figuras 7 a 13 con el formato "Figura N. Título" y los mismos
  nombres de pantalla de la Tabla 11.
- Nota de 7.4.3.1: la Tabla 1 queda reemplazada por la Tabla 7.
- BIBLIOGRAFÍA con tilde y entrada del repositorio (RAMOS SANDOVAL…) en la
  bibliografía, porque la nota 111 lo cita.

Tarea: mejorar el diseño del capítulo 8 sin cambiar su contenido ni su
estructura de fases. Reglas:
1. El formato final (márgenes, interlineado, tamaños, tabla de contenido,
   listas de tablas y figuras) se aplica una sola vez en Word. En Google Docs
   solo se corrige lo que hace que el texto sea inconsistente.
2. Trabaja en modo sugerencia y relee cada sección antes de editarla. Para cambiar
   un título numerado, selecciona solo su texto, nunca el párrafo completo
   (se pierde el numeral). Al buscar, comprueba "1 de N": la búsqueda también
   encuentra texto tachado y notas al pie.
3. No toques Objetivos (4.1/4.2), la frase de la Introducción ni la
   introducción de Resultados: siguen pendientes de decisión.
4. Antes de cambios de estructura (mover tablas a un anexo), muestra la
   propuesta a Emanuel y a Daniel y espera su confirmación.

Puntos de diseño a resolver, en este orden:
A. Títulos de tablas y figuras: un solo formato en los capítulos 7 y 8,
   "Tabla N. Título" o "Figura N. Título", arriba, con mayúscula inicial y
   sin punto final, y "Fuente: elaboración propia" abajo. Pendientes en el
   capítulo 7: "Tabla 1 Requisitos Técnicos Funcionales", "Figura 5 Flujo de
   actividades…", "Figura 6 Diagrama de Componentes – …".
B. Estilos: el párrafo que abre 8.2.2.4 ("Cada componente funcional…") y la
   nota de edición posterior a la Tabla 17 están en estilo "Título"; pasarlos
   a texto normal (Arial 12, justificado) como el resto del cuerpo. Hay viñetas
   sueltas delante de los títulos de la Tabla 1 y de las Figuras 3, 4 y 5.
C. Párrafos vacíos: el título vacío de nivel 3 antes de 8.2.2, los renglones
   vacíos entre figuras y los diez párrafos vacíos antes de BIBLIOGRAFÍA
   (reemplazarlos por un salto de página; la bibliografía va en hoja nueva,
   centrada y sin numeral).
D. Tablas largas: activar "repetir fila de encabezado" en las que pasan de una
   página (6, 7, 8, 12 a 17, 19 a 22), que no se partan filas, y anotar que en
   Word se agrega "(Continuación)".
E. Propuesta para decidir (no aplicar sin confirmación): pasar las seis
   fichas técnicas (Tablas 12 a 17, unas seis páginas) a un Anexo A y dejar en
   8.2.2.4 una tabla resumen (componente, archivos, requisitos, estado). El
   capítulo se lee más rápido y la norma admite anexos como material
   complementario.
F. Señalar sin corregir:
   - Los títulos de 3.er nivel de todo el documento están en mayúscula
     sostenida, y la NTC pide mayúscula inicial. Es una decisión de todo el
     documento para el paso a Word.
   - En 6.3 los títulos están en Tipo Título ("Normativa Nacional Sobre Ruido Y…").
   - La bibliografía y la nota 10 dicen Python 3.9; el capítulo 8 dice 3.13.
   - Las capturas de las Figuras 8 a 12 muestran "Activar Windows" y son de
     una versión anterior.

Al terminar: registra en tu bitácora lo que cambiaste, actualiza
FIGURAS_Y_TABLAS_PENDIENTES.md si cambian números, y haz commit y push.
```
