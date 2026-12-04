# Protocolo: redactar en Google Docs y dar el formato académico final en Word

Acordado por los autores el 2026-12-02. Complementa `DOCUMENTO_MAESTRO_GOOGLE_DOCS.md` y `ACADEMIC_STANDARDS.md` de esta misma carpeta.

## Decisión
1. El contenido del trabajo de grado se redacta y completa en el Google Doc compartido.
2. El formato académico (ICONTEC, NTC 1486:2022) **no** se ajusta en Google Docs. Se aplica una sola vez, al final, sobre una copia exportada a Word (.docx).
3. Antes de entregar se hace una validación completa de formato contra `ACADEMIC_STANDARDS.md`, con la lista de verificación de este documento.

Esto ya coincidía con lo previsto en `ACADEMIC_STANDARDS.md` §9: primero se completa el contenido y después se aplica el formato, para no reformatear dos veces.

## Qué se conserva al pasar de Google Docs a Word
- Texto, títulos y su jerarquía, si se usan los estilos de título de Google Docs ("Título 1" a "Título 4").
- Notas al pie (sistema de citación numérica de la NTC 1486). En la conversión de Word a Google Docs se conservaron las 69.
- Tablas, imágenes, negritas, cursivas y listas.
- Márgenes, tamaño de página y fuente, aunque se vuelven a fijar en Word de todos modos.

## Qué hay que rehacer o revisar en Word al final
| Elemento | Motivo | Acción final |
|---|---|---|
| Tabla de contenido, lista de tablas y lista de figuras | Google Docs no exporta los campos de Word | Regenerarlas en Word a partir de los estilos y títulos |
| Numeración de tablas y figuras | En el original ya aparecían números vacíos ("Figura .") y referencias rotas ("Error: Reference source not found") | Insertar títulos con numeración automática de Word (consecutiva simple, título arriba y fuente abajo, según NTC 1486 4.2.2.3) |
| Ecuaciones | La ecuación (4) de %ALCons perdió su estructura en la conversión | Revisar todas las ecuaciones en Word y rehacer las dañadas, numeradas entre paréntesis al margen derecho (convención del equipo; la norma no cubre ecuaciones) |
| Estilos personalizados de Word | Google Docs solo conserva estilos estándar | Aplicar los estilos ICONTEC (plantilla o reasignación de estilos) |
| Saltos de sección y numeración de páginas preliminares | Google Docs maneja la numeración por secciones de forma limitada | Configurarlo en Word |
| Interlineados particulares | Sencillo en el cuerpo y doble en resumen e introducción (decisión del proyecto, `ACADEMIC_STANDARDS.md` §2) | Aplicarlos en Word |

## Reglas mientras se redacta en Google Docs (para que el paso final sea rápido)
1. Usar los estilos de título de Google Docs para capítulos y subtítulos; no simular un título con negrita o tamaño de letra manual.
2. Citar siempre con la herramienta de notas al pie (Insertar > Nota al pie). No escribir "[n]" a mano.
3. Escribir los títulos de tablas y figuras con texto uniforme ("Tabla N. Título" arriba y "Fuente: ..." abajo), aunque el número se asigne al final.
4. Para una ecuación nueva o compleja, escribirla con el editor de ecuaciones de Google Docs o dejar el marcador [ECUACIÓN N: descripción], para rehacerla en Word.
5. No dedicar tiempo a márgenes, interlineados, sangrías ni portada en Google Docs: eso se hace una sola vez al final.
6. No construir manualmente la tabla de contenido ni las listas de tablas y figuras.

## Lista de verificación final (Word, antes de entregar)
- [ ] Márgenes de 2 cm (3 cm a la izquierda si se imprime y encuaderna); número de página centrado a 1 cm del borde inferior.
- [ ] Fuente Arial (o Times New Roman) de 12 puntos.
- [ ] Capítulos en hoja nueva; títulos con numeración decimal y la presentación de la NTC 1486 4.2.2.2.
- [ ] Interlineado sencillo en el cuerpo; doble en resumen e introducción.
- [ ] Citas numéricas a pie de página con Ibíd. y Op. cit. aplicados correctamente; sin citas autor-año.
- [ ] Bibliografía en orden alfabético, con los elementos de cada tipo de fuente y sin duplicados.
- [ ] Tablas y figuras con numeración consecutiva, título arriba y fuente abajo; listas regeneradas.
- [ ] Tabla de contenido regenerada y coincidente con el cuerpo.
- [ ] Ecuaciones revisadas una por una (en especial la (4) de %ALCons, con 3,16 × Dc).
- [ ] Ninguna referencia rota ("Error: Reference source not found").
- [ ] Portada y página de presentación con el mismo año.
- [ ] Decisiones abiertas de `ACADEMIC_STANDARDS.md` §8 resueltas por los autores (por ejemplo, tamaño de papel).

## Prueba temprana recomendada
Antes de avanzar mucho, exportar el Google Doc a .docx (Archivo > Descargar > Microsoft Word) y revisar qué se conserva. Así se confirma este protocolo con evidencia y no al final.
