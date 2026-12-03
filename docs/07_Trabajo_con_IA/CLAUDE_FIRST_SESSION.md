# Prompt — Primera sesión con Claude Code

Copia este prompt en Claude Code después de abrir el repositorio.

------------------------------------------------------------------------

Quiero que trabajemos sobre este repositorio como un proyecto real de
ingeniería de software y de grado.

Antes de modificar cualquier archivo:

1.  verifica la raíz del repositorio;
2.  ejecuta `git status`;
3.  verifica la rama actual y el remoto;
4.  lee `CLAUDE.md`;
5.  lee `AI_RULES.md`;
6.  lee:
    - `docs/00_General/PROJECT_CONTEXT.md`
    - `docs/00_General/CURRENT_STATE.md`
    - `docs/07_Trabajo_con_IA/AI_ROLES.md`
    - `docs/01_Arquitectura_y_Desarrollo/ARCHITECTURE.md`
    - `docs/03_Modulos_y_Requisitos/REQUIREMENTS.md`
    - `docs/02_Modelo_Acustico_y_Datos/ACOUSTIC_MODEL.md`
    - `docs/04_Interfaz_y_Recursos/UI_INVENTORY.md`
    - `docs/06_Historial_y_Decisiones/DECISIONS.md`
    - `docs/01_Arquitectura_y_Desarrollo/INTEGRATION.md`
    - `docs/00_General/HANDOFF.md`
    - `docs/05_Calidad_y_Validacion/CODEBASE_AUDIT.md`
    - `docs/01_Arquitectura_y_Desarrollo/NAMING_AND_TRACEABILITY.md`
    - `docs/05_Calidad_y_Validacion/TESTING.md`

Después haz una auditoría del código real.

Quiero que identifiques: - punto de entrada; - flujo principal de la
aplicación; - módulos activos; - módulos duplicados/legacy; -
dependencias; - rutas de recursos; - puntos de acoplamiento; - funciones
de cálculo; - flujo de datos Excel → modelo → UI; - flujo de datos
diccionarios → modelo → UI; - flujo de resultados → PDF; - ausencia de
pruebas; - riesgos técnicos.

REGLA CRÍTICA: No cambies nombres de variables, funciones, clases,
atributos o claves existentes salvo que exista una razón clara. Si
propones un renombramiento, primero muestra el impacto y asegúrate de
actualizar TODAS las referencias.

No hagas todavía una gran refactorización.

Tu primera entrega debe ser un informe técnico de auditoría con: 1.
arquitectura real; 2. mapa de dependencias; 3. problemas encontrados; 4.
riesgos; 5. prioridades P0/P1/P2/P3; 6. estrategia de pruebas; 7.
propuesta de roadmap.

Después quiero que esperes mi decisión sobre qué punto implementar
primero.

No inventes comportamiento que no hayas verificado leyendo el código.

## Si tu tarea es académica, no técnica (añadido 2026-12-02)

Si quien te invoca te pide trabajar sobre el documento de grado
(`Academico/proyectoGradoSoftware.docx`) en vez de sobre el código, lee
primero, en este orden:

1. `docs/07_Trabajo_con_IA/AI_ROLES.md` — sección "Reglas para el trabajo
   de alineación académica" (las 10 reglas vigentes).
2. `docs/08_Alineacion_Academica/ACADEMIC_ALIGNMENT.md` — especialmente
   su sección final, "Informe de transferencia", que resume el estado
   real sin necesidad de ninguna conversación anterior.
3. `docs/08_Alineacion_Academica/CHAPTER_MAPPING.md`,
   `EVIDENCE_MATRIX.md` y `ACADEMIC_STANDARDS.md`.
4. El documento `Academico/proyectoGradoSoftware.docx` y, si necesitas
   contexto del antecedente, `Academico/Documento Base - Evaluacion de
   las condiciones acusticas.pdf`.

No asumas que el trabajo académico está completo por el hecho de que
existan estos archivos — revisa la sección "Pendiente, en orden de
prioridad" del Informe de transferencia antes de proponer nada nuevo.
