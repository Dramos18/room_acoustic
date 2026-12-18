# Mapeo de capítulos — `proyectoGradoSoftware.docx`

Corte de revisión: 2026-12-02. Basado en la lectura completa del Word (52
páginas, 508 párrafos) y en las decisiones confirmadas por los autores
registradas en `ACADEMIC_ALIGNMENT.md`. No reemplaza el Word; es la guía de
qué hacer con cada capítulo antes de darlo por definitivo.

## 1. Introducción

- **Contenido actual:** completo, coherente con el problema y los objetivos.
- **Conservar:** todo el texto actual.
- **Corregir:** la frase *"La validación del software se llevará a cabo
  mediante la comparación entre los resultados obtenidos y mediciones reales
  realizadas en las aulas del Bloque H"* debe ajustarse a la decisión tomada
  (ver `ACADEMIC_ALIGNMENT.md` §10): la validación experimental no se
  realizó y queda como trabajo futuro.
- **Respaldo en el repositorio:** `docs/00_General/PROJECT_CONTEXT.md`.
- **Dependencia:** ninguna.

## 2. Planteamiento del Problema

- **Contenido actual:** completo (Definición, Delimitación, Pregunta problema).
- **Conservar:** todo.
- **Corregir/ampliar:** nada identificado.
- **Respaldo:** consistente con el repositorio actual.

## 3. Justificación

- **Contenido actual:** completo y bien argumentado.
- **Conservar:** todo.

## 4. Objetivos

- **Contenido actual:** objetivo general + 4 específicos.
- **Conservar:** la redacción de los 4 objetivos — **no se modifican**, por
  instrucción expresa de los autores.
- **Corregir:** ninguno en su texto; lo que cambia es cómo se reporta su
  cumplimiento en Conclusiones (ver `EVIDENCE_MATRIX.md`).
- **Dependencia:** el Objetivo 3 condiciona directamente el capítulo de
  Conclusiones (debe declararse como limitación, no como logrado).

## 5. Antecedentes

- **Contenido actual:** completo, bien referenciado, incluye explícitamente
  a Rodríguez y Jimeno (2020) como antecedente directo.
- **Conservar:** todo.

## 6. Marco Referencial (Teórico, Conceptual, Legal)

- **Contenido actual:** completo y correcto en su mayoría.
- **Corregir (puntual, alta prioridad):**
  - El umbral de Peutz: el texto dice *"distancia menor a 3,5 veces la
    distancia crítica"*; debe decir **3,16** (D-020, ver `ACADEMIC_ALIGNMENT.md` §4.2).
  - La referencia a NTC 4595 como norma que *"introduce las fórmulas de
    Sabine y Eyring"* no está verificada — ver `ACADEMIC_STANDARDS.md` §3.
- **Respaldo:** `docs/02_Modelo_Acustico_y_Datos/ACOUSTIC_MODEL.md`,
  `docs/02_Modelo_Acustico_y_Datos/ALCONS_CLASSIFICATION_REVIEW.md`.

## 7. Metodología

- **Estado (2026-12-14):** reescrito y **aceptado** en el Google Doc.
  Estructura: 7.1 Tipo y enfoque (tabla), 7.2 Unidad de análisis y fuentes
  de datos, 7.3 Operacionalización de las variables, 7.4 Marco metodológico
  integrado (7.4.1 IDEAL, 7.4.2 desarrollo incremental y Kanban, 7.4.3
  fases 7.4.3.1–7.4.3.5, numeradas según NTC 1486 hasta el 4.º nivel).
- **Resuelto:** la Fase de pruebas ahora distingue verificación matemática
  y usabilidad; la validación experimental queda fuera del alcance (6.1.6).
  Plan de pruebas en Tabla 5, respaldado por
  `docs/05_Calidad_y_Validacion/PLAN_DE_PRUEBAS.md`.
- **Pendiente del equipo:** fechas reales (≈ 3 meses, pausa, ajustes;
  Kanban retomado o no), figuras PlantUML marcadas en cursiva, traslados de
  tabla/figuras a 8.2.1 y 8.2.2, tabla de requisitos no funcionales,
  renumeración final. Ver `docs/00_General/HANDOFF.md`.
- **No tocar sin instrucción:** objetivo específico 3, 4.1/4.2 y la frase
  de la Introducción ("mediciones reales"), todavía sin decidir.
- **Revisión integral (2026-12-18), pendiente de aplicar al Google Doc:**
  ver `CAPITULO_7_REVISION.md`. 7.4 pasa a «Diseño metodológico» (tres
  niveles y correspondencia con los OE); figuras 1, 2 y 5 nuevas; se
  resuelven las fechas registradas en el repositorio. Queda pendiente la
  fecha de inicio de la primera etapa.

## 8. Resultados y Desarrollo — el capítulo con más trabajo pendiente

### 8.1 Fase de Análisis
- **Contenido actual:** título sin desarrollar (vacío).
- **Desarrollar:** de dónde salieron los requisitos (revisión bibliográfica
  + Documento Base 2020 + código real). Respaldo:
  `docs/03_Modulos_y_Requisitos/MODULES_SPECIFICATION.md`,
  `docs/03_Modulos_y_Requisitos/REQUIREMENTS.md`.

### 8.2 Fase de Diseño
- **Contenido actual:** completo — arquitectura, interfaz, navegación,
  4 fichas técnicas, diseño de base de datos. 15 figuras reales.
- **Corregir (alta prioridad):**
  - Tabla 2 (ficha técnica RT): dice `calculoRT.py`; el módulo activo es
    **`Modelo/calculoRT2.py`**.
  - Tabla 3 (ficha técnica Inteligibilidad): dice `%alcons.py`; el módulo
    activo es **`Modelo/alcons2.py`** (clase `AlconsCalculator`).
  - Tabla 3, clasificación: lista 5 categorías; faltan 6 — agregar
    **"Crítico"** (D-019).
  - Descripción de "Ayuda" en el flujo de navegación: no coincide con Ayuda
    V1 (ver `ACADEMIC_ALIGNMENT.md` §4.5) — reescribir según el menú
    interactivo de 6 secciones realmente implementado.
- **Conservar:** el resto, es evidencia sólida y real.

### 8.3 Fase de Implementación — no existe, hay que redactarla
- **Desarrollar:** cómo se construyó cada módulo, decisiones técnicas
  reales (D-011 a D-020).
- **Respaldo disponible en el repositorio:**
  `docs/06_Historial_y_Decisiones/CHANGELOG.md`,
  `docs/06_Historial_y_Decisiones/DECISIONS.md`,
  `docs/06_Historial_y_Decisiones/DEVELOPMENT_HISTORY.md`.
- **Evidencia faltante:** ninguna — el material ya existe, es trabajo de
  redacción, no de investigación nueva.

### 8.4 Fase de Prueba — no existe, hay que redactarla
- **Desarrollar:** diferenciar explícitamente pruebas funcionales, de
  regresión, verificación matemática — de la validación experimental
  (que no se realizó, ver `EVIDENCE_MATRIX.md`).
- **Respaldo:** `docs/05_Calidad_y_Validacion/TESTING.md`,
  `docs/05_Calidad_y_Validacion/SOFTWARE_VALIDATION.md`,
  `docs/05_Calidad_y_Validacion/CODEBASE_AUDIT.md`.

### 8.5 Fase de Implementación Final — no existe, hay que redactarla
- **Desarrollar:** entrega, repositorio, estado final del software.
- **Respaldo:** `docs/00_General/HANDOFF.md`, este mismo repositorio.

## 9. Conclusiones — no existe, hay que redactarla

- **Desarrollar:** síntesis honesta objetivo por objetivo, usando
  `EVIDENCE_MATRIX.md` como base directa.
- **Debe incluir explícitamente:** la declaración de limitación del
  Objetivo 3 (texto propuesto en `ACADEMIC_ALIGNMENT.md` §10).
- **Dependencia:** no puede redactarse con rigor antes de completar 8.3-8.5.

## 10. Recomendaciones / Trabajo Futuro — no existe, hay que redactarla

- **Desarrollar:** validación experimental pendiente (instrumentos,
  protocolo ISO 3382-1); evaluación de usabilidad (si no se ejecuta ahora);
  mención breve a la extensión móvil
  (`docs/01_Arquitectura_y_Desarrollo/FUTURE_MOBILE_APPLICATION.md`).
- **No hacer:** desarrollar aquí el contenido completo de la propuesta
  móvil — solo remitir al documento técnico.

## 11. Bibliografía

- **Contenido actual:** completa, sin duplicados evidentes detectados.
- **Corregir:** formato de citación según el sistema que se defina en
  `ACADEMIC_STANDARDS.md` (NTC 1486:2022, confirmado por los autores).
- **Pendiente de verificar:** correspondencia exacta entre cada cita en el
  cuerpo del texto y su entrada en la bibliografía final (revisión manual,
  no se ha hecho todavía de forma exhaustiva).

## 12. Anexos — a evaluar

- **No existen todavía.** El Documento Base de 2020 sí tiene 5 anexos
  (encuestas, fotos, cálculos). Evaluar si conviene anexar capturas del
  software actual, los 23 resultados calculados, o el detalle de las
  decisiones D-011 a D-020 — decisión de los autores, no determinada aquí.

## Dependencias entre apartados (resumen)

```
Objetivo 3 (no modificable)
   └── condiciona → Conclusiones (declarar limitación)
                       └── requiere → 8.3, 8.4, 8.5 redactados primero

Corrección 3,16·Dc (Marco Teórico)
   └── debe ser coherente con → Ficha técnica Tabla 3 (Fase de Diseño)
                                  └── y con → Clasificación de 6 niveles

ACADEMIC_STANDARDS.md (formato ICONTEC)
   └── se aplica al final, sobre → todos los capítulos ya corregidos
       (no antes — evita reformatear dos veces)
```
