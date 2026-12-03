# Documento maestro del trabajo de grado — Google Docs

Desde el 2026-12-02 el documento académico se edita en Google Docs. Se creó a partir de `Academico/proyectoGradoSoftware.docx` (commit 6221e32), que desde esa fecha queda **desactualizado** y solo sirve como referencia histórica.

- **Google Doc de trabajo compartido (editar aquí):** https://docs.google.com/document/d/1VGd8Wu0TrkfYjvdgiXQ3iOFWhgYV9s-VshYOKDywAUM/edit
  - Título: "Room Acoustic - Trabajo de grado (version de trabajo compartida)"
  - Propietario: la cuenta universitaria de Daniel.
- **Copia .docx original subida a Drive (respaldo, no editar):** https://docs.google.com/document/d/1BWzj5Bimv_DOVHwaWDKQw7aKmzVm8nK7/edit
- **Plan de trabajo para terminar el documento:** `PLAN_DE_TRABAJO_DOCUMENTO.md` (esta carpeta); versión editable en https://claude.ai/artifact/5xnpRnv5pnda7yzw9dpVgq
- **Protocolo de formato:** `PROTOCOLO_FORMATO_FINAL.md` (esta carpeta).

## Verificación de la conversión .docx → Google Docs
- Tablas: 13 de 13.
- Notas al pie: 69 de 69.
- Imágenes: presentes (16 archivos de imagen en el .docx original).
- Ecuación (4) de %ALCons (Marco Teórico): perdió la estructura de llave con dos renglones y quedó en una sola línea. Hay que rehacerla antes de la versión final.
- Ecuaciones (1) a (3) y las fórmulas de Dc y R: se conservaron.

## Reglas de trabajo concurrente
- Antes de editar, volver a leer el Google Doc: puede haber cambios del otro autor o de su sesión de IA.
- Avisar qué sección se va a editar antes de hacerlo.
- Mostrar el texto exacto propuesto antes de insertarlo.

## Cómo se narra el desarrollo del software (instrucción de los autores, 2026-12-02)
- El documento cuenta el desarrollo completo desde el día cero, en este orden:
  - Preparación del entorno: PyCharm, Python, PySide6, Qt Designer e identificación de librerías.
  - Primeras interfaces.
  - Modelo de cálculo.
  - Base de datos de las 23 aulas.
  - Reportes PDF.
  - Integración MVC.
  - Etapa final de refinamiento.
- Evidencia: el primer commit del repositorio (2025-04-20) ya tenía 70 archivos y unas 12.700 líneas, con los tres módulos, las interfaces .ui y el reporte PDF. El Word se creó el 2025-05-02. El apoyo con IA empezó en septiembre de 2026, sobre esa base ya avanzada.
- La documentación de `docs/` (desde el 2026-09-07) solo cubre la etapa final. No debe usarse para concluir que el software empezó en esa fecha ni que ya estaba consolidado.
- Lo que el repositorio no registra de la etapa inicial lo aportan los autores; no se completa con suposiciones.

## Mención de la IA en el documento (instrucción de los autores, 2026-12-02)
- El documento no describe el proceso de trabajo con asistentes de IA ni lo presenta como eje del desarrollo.
- Solo se menciona donde sea pertinente y con su peso real: un recurso de apoyo en la etapa final. Puede ser una frase en la metodología, o una declaración breve si el director o la universidad la exigen (pendiente de confirmar).
- Nunca se afirma nada contrario a lo que ocurrió.
