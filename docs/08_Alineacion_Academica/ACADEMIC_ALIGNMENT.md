# Alineación entre el documento académico y Room Acoustic

## 1. Propósito y fuentes revisadas

Este documento registra la relación entre el Word académico suministrado como `proyectoGradoSoftware.docx` y la documentación/código del repositorio `Dramos18/room_acoustic`.

Fuentes consideradas:

- Documento Word de trabajo de grado, 57 páginas.
- `CLAUDE.md` y `AI_RULES.md`.
- `docs/00_General/PROJECT_CONTEXT.md`, `docs/01_Arquitectura_y_Desarrollo/ARCHITECTURE.md`, `docs/02_Modelo_Acustico_y_Datos/ACOUSTIC_MODEL.md`, `docs/03_Modulos_y_Requisitos/REQUIREMENTS.md`, `docs/01_Arquitectura_y_Desarrollo/DEPENDENCIES.md`, `docs/03_Modulos_y_Requisitos/REPORTS.md`, `docs/04_Interfaz_y_Recursos/UI_INVENTORY.md`, `docs/06_Historial_y_Decisiones/DECISIONS.md`, `docs/06_Historial_y_Decisiones/CHANGELOG.md`, `docs/00_General/HANDOFF.md`, `docs/05_Calidad_y_Validacion/TESTING.md` y `docs/02_Modelo_Acustico_y_Datos/ALCONS_CLASSIFICATION_REVIEW.md`.

**Corte de revisión:** 2026-11-27.  
**Importante:** esta es una revisión de trazabilidad documental, no una aprobación académica del contenido ni una validación independiente de las ecuaciones.

## 2. Base académica identificada en el Word

El Word presenta el proyecto bajo el título:

> Software para evaluar la acústica en aulas: tiempo de reverberación e inteligibilidad de la palabra.

Identifica como contexto institucional a la Universidad del Atlántico, Facultad de Ingeniería, Programa de Ingeniería Industrial, y como escenario de aplicación las aulas del Bloque H.

### 2.1 Problema y alcance

El documento plantea la necesidad de una herramienta computacional accesible para evaluar parámetros acústicos de aulas, especialmente tiempo de reverberación e inteligibilidad de la palabra. Delimita el alcance a recintos cerrados de uso educativo y describe el ingreso manual de información, sin integración automática de sensores.

La base de datos de 23 tipos de aulas del Bloque H aparece como alcance específico, con posibilidad de introducir manualmente datos de otros recintos.

### 2.2 Objetivo general y objetivos específicos transcritos como base

**Objetivo general del Word:**

“Desarrollar un software especializado para evaluar la acústica en aulas de clase, mediante el análisis del tiempo de reverberación y la inteligibilidad del habla, con el fin de proporcionar datos precisos que permitan optimizar las condiciones acústicas en entornos educativos.”

**Objetivos específicos del Word:**

1. Desarrollar algoritmos de cálculo acústico para determinar el tiempo de reverberación y la inteligibilidad de la palabra.
2. Diseñar una interfaz de usuario intuitiva, amigable y accesible que permita ingresar datos de las aulas y visualizar los resultados de las evaluaciones acústicas de manera clara y comprensible.
3. Validar el software mediante mediciones reales y generar un informe técnico sobre su usabilidad y precisión.
4. Permitir la personalización del análisis acústico, ajustando parámetros, modelos de cálculo y formatos de salida.

Estos objetivos se conservan como formulación del documento académico. El estado de cumplimiento de cada uno debe demostrarse con evidencia específica; no se presume por la mera existencia de una función.

### 2.3 Metodología descrita

El Word caracteriza el trabajo como investigación aplicada y tecnológica, con enfoque cuantitativo. Describe un desarrollo iterativo que se alinea con principios ágiles, organizado en cinco fases:

1. Análisis.
2. Diseño.
3. Implementación.
4. Prueba.
5. Implementación final.

También menciona el método I.D.E.A.L. como guía conceptual y una arquitectura MVC ampliada con capas de datos y recursos, denominada MVC+S en el capítulo de resultados.

## 3. Correspondencia entre el Word y el software documentado

| Tema | Word académico | Estado técnico documentado | Acción antes de actualizar la tesis |
|---|---|---|---|
| Tiempo de reverberación | Sabine y Eyring | M1 implementa ambos modelos por bandas | Actualizar descripción, pantallas y evidencia desde la versión actual |
| Inteligibilidad | %ALCons mediante Peutz | M2 propio y opción integrada al flujo RT; resultado dedicado | Actualizar el flujo y la pantalla de resultados |
| Base Bloque H | 23 tipos de salones | 23 tipos en diccionarios Python | Confirmar etiquetas, integridad y datos vigentes |
| Coeficientes de materiales | Tablas en hojas Excel | Excel + `openpyxl`/pandas según documentación | Identificar archivo(s), hojas, columnas, bandas y origen de datos |
| Reportes | Exportación PDF | Reportes RT e inteligibilidad con sistema visual estandarizado | Sustituir capturas y documentar estructura actual |
| Interfaz | Pantallas de bienvenida, módulos y formularios | M1/M2/M3 refinados; Ayuda V1 incorporada | Actualizar capturas, nombres de pantallas y navegación |
| Clasificación %ALCons | El Word presenta la valoración de forma general y una tabla previa | D-019 implementa seis categorías operativas | Explicar diferencia entre fuente bibliográfica y decisión del proyecto |
| Arquitectura | MVC / MVC+S | Repositorio separado en Modelo, Vista, Controlador, Datos y Recursos | Actualizar diagrama con estructura y dependencias reales |
| Validación | Propone comparación con mediciones reales | Hay procedimientos manuales y comparaciones de regresión documentadas; la validación experimental permanece pendiente | Separar validación matemática, pruebas de software y validación experimental |
| Plataforma | PyCharm, Python, PySide6/Qt Designer | Entorno fijado y probado en Linux/SteamOS | Actualizar versión de Python/dependencias y registrar compatibilidad Windows como pendiente |

## 4. Discrepancias y asuntos que necesitan resolución

### 4.1 Portada y fechas del documento

En las primeras páginas aparece una portada con año 2025 y otra página de presentación del trabajo de grado con año 2020. Debe confirmarse cuál es la fecha correcta de la versión y eliminarse la inconsistencia antes de producir una versión académica final.

### 4.2 Ecuación/umbral por tramos del modelo de Peutz

**Criterio confirmado para la versión del software: 3,16 × Dc (D-020, 2026-11-27).**

El Word suministrado describía el régimen cercano con un umbral de 3,5 × Dc (páginas 23–24), mientras que `Modelo/alcons2.py::calcular_alcons` implementa 3,16 × Dc. El equipo confirmó que la documentación del software y la versión académica que describa esta implementación deben adoptar **3,16 × Dc**. No se modificó el código porque ya aplica ese valor.

La revisión de `docs/02_Modelo_Acustico_y_Datos/ALCONS_CLASSIFICATION_REVIEW.md` §3 registra que el artículo de 2025 localizado para el proyecto presenta el mismo umbral por tramos y lo atribuye al modelo de Peutz mediante una referencia secundaria. Esto aporta consistencia documental, pero no equivale a una comprobación directa de la fuente primaria original. La trazabilidad bibliográfica primaria debe completarse antes de afirmar que la formulación ha sido validada exhaustivamente.

**Acción sobre el manuscrito:** sustituir la descripción de 3,5 × Dc por 3,16 × Dc en la explicación, ecuación, pseudocódigo, tablas o figuras donde aparezca, y comprobar que no queden referencias contradictorias. Registrar la edición y mantener el Word como documento académico editable; este cambio documental no se ha realizado en esta actualización.

### 4.3 Fórmula de distancia crítica

La inspección directa de `Modelo/alcons2.py` permite identificar el comportamiento implementado:

- **Expresión activa:** `Dc = 0.21 · sqrt(V / TR_2000Hz)`, llamada desde `generar_reporte()` mediante `calcular_dc()`.
- **Expresión alternativa no activa:** `Dc' = 0.14 · sqrt(Q · R)`, disponible en `calcular_distancia_critica()`, pero cuya llamada dentro de `generar_reporte()` permanece comentada.

Por tanto, la primera es la distancia crítica que utiliza el flujo actual del software. No se afirma que ambas expresiones sean equivalentes. La revisión bibliográfica secundaria del proyecto indica que las ecuaciones de Dc y R están insertadas como imágenes y no pudieron verificarse carácter por carácter. Se requiere consultar la fuente primaria (y el trabajo académico antecedente cuando esté disponible) antes de decidir si la expresión activa es la adecuada para el marco teórico definitivo.

**Acción sobre el manuscrito:** describir como implementación vigente la fórmula activa y señalar la alternativa solo si se explica como una expresión no utilizada o antecedente. No trasladar la fórmula alternativa al algoritmo ni afirmar que fue evaluada.

### 4.4 Módulo de Inteligibilidad

El Word describe un formulario independiente y un cuadro de texto informativo. El estado actual documentado incluye un formulario con campos específicos, validación inline, pantalla de resultados propia y clasificación de seis niveles. La tesis necesita describir el comportamiento que existe actualmente y actualizar sus capturas.

### 4.5 Ayuda

El Word describe Ayuda como un espacio para manual de usuario, créditos, archivos de referencia y datos de contacto. La implementación Ayuda V1 documentada en octubre de 2026 es una guía interactiva de seis secciones. Revisar el contenido real y actualizar la descripción; no asumir que la V1 incluye todas las funciones enumeradas en el Word antiguo.

### 4.6 Validación académica vs. pruebas de software

El Word establece criterios de aceptación como error menor al 10 % para RT en al menos tres aulas y error ≤ 5 % para inteligibilidad frente a referencias. La documentación del repositorio también registra pruebas de regresión, comparación de resultados entre commits, pruebas de interfaz y generación PDF.

Estas actividades no son intercambiables:

- **Prueba unitaria:** verifica una función o fórmula con entradas controladas.
- **Prueba de integración:** verifica el flujo entre componentes.
- **Regresión:** verifica que cambios no alteren resultados previos.
- **Validación experimental:** contrasta el modelo/software contra mediciones reales o referencias experimentales identificadas.

No afirmar que el objetivo de validación mediante mediciones reales está cumplido hasta reunir registros de mediciones, condiciones de ensayo, instrumentos, incertidumbre, valores de referencia, resultados del software y análisis de error.

**Aclaración confirmada por los autores (2026-12-02)** sobre la frase de la Metodología, Fase de Prueba: *"Validación con salones reales del bloque H"*. Los autores confirman que esa frase se refiere a usar las **dimensiones y materiales reales** de las 23 aulas del Bloque H como datos de entrada para comprobar que el software calculaba correctamente — es decir, una **prueba funcional con datos reales**, no una medición física con instrumentos. No es una afirmación falsa; es una redacción ambigua que conviene reescribir en el Word para que no se confunda con validación experimental. Recomendación de reescritura: *"Prueba funcional del motor de cálculo utilizando los datos reales de las 23 aulas del Bloque H como entrada, verificando la consistencia de los resultados obtenidos."*

### 4.7 Errores de cálculo conocidos en el Documento Base (2020)

Los autores confirman (2026-12-02) que el Documento Base de Rodríguez y
Jimeno (2020) contiene errores de cálculo identificados y ya corregidos
en el criterio del equipo actual — no se trata de una fórmula distinta,
sino de valores mal calculados en la fuente de 2020. Por esta razón, al
contrastar un resultado del software actual contra el Documento Base
(por ejemplo, el área total reportada para el salón tipo 1, 293,04 m²,
que no se reconstruye con una fórmula simple de área de superficies a
partir de las dimensiones registradas), **no debe asumirse que la cifra
de 2020 es la referencia correcta a reproducir**. El software actual es
el que debe tratarse como fuente de verdad del cálculo; cualquier
contraste con 2020 (ver `FUTURE_MOBILE_APPLICATION.md` §9-10 y la
discusión de la "Alternativa A" en la consulta de validación) debe
presentarse como verificación cruzada con matices, no como confirmación
de que ambos documentos deben coincidir cifra por cifra.

### 4.8 Estado del manuscrito

El archivo suministrado tiene 57 páginas y el contenido extraído llega al diseño de la estructura de datos y la bibliografía. No se observan capítulos desarrollados de conclusiones ni recomendaciones en el material revisado. La tabla de contenido también termina en el capítulo metodológico, aunque el cuerpo alcanza el capítulo 8.

El manuscrito contiene además referencias de campo sin resolver (“Error: Reference source not found”), números de figuras/tablas incompletos y entradas bibliográficas que requieren normalización y revisión de pertinencia. Estos son asuntos editoriales y de estructura, no defectos del software.

## 5. Evidencias necesarias para cerrar la relación software–tesis

| Evidencia | Uso académico | Estado |
|---|---|---|
| Código/commit de la versión evaluada | Identificar versión del producto evaluado | Pendiente de fijar versión de evaluación |
| Casos de cálculo de referencia | Sustentar exactitud de Sabine/Eyring/Peutz | Pendiente de consolidación |
| Datos medidos de aulas | Validación experimental | No aportados en este paquete |
| Matriz de error | Cuantificar diferencias por aula y frecuencia | Pendiente |
| Capturas actuales de M1/M2/M3/Ayuda | Describir interfaz implementada | Requiere capturas de versión actual |
| Ejemplos PDF actuales | Evidenciar salidas del sistema | Requiere revisión visual final |
| Inventario de aulas y fuentes | Sustentar la base de datos de 23 tipos | **Resuelto (2026-12-02):** geometría, materiales y coeficientes de absorción trazados al Documento Base de Rodríguez y Jimeno (2020), `Academico/Documento Base - Evaluacion de las condiciones acusticas.pdf` — ver `docs/02_Modelo_Acustico_y_Datos/ACOUSTIC_DATA_CATALOG.md` §1.1 |
| Matriz requisito–implementación–prueba | Demostrar cumplimiento de objetivos | Construida — ver `EVIDENCE_MATRIX.md` |
| Prueba de instalación reproducible | Sustentar transferencia/ejecución | Linux/SteamOS documentado; Windows POR VALIDAR |
| Tablero Kanban (Figura 1 del Word) | Evidenciar la metodología ágil descrita | **Confirmado (2026-12-02):** los autores confirman que es una captura real de un tablero de GitHub usado durante el desarrollo, no una ilustración retrospectiva |

## 6. Matriz de cumplimiento de objetivos: estado preliminar

| Objetivo específico | Evidencia disponible | Estado preliminar |
|---|---|---|
| Algoritmos RT e inteligibilidad | M1, M2, documentación de modelos y decisiones | Implementado en el software; validación académica final por consolidar |
| Interfaz intuitiva y visualización | UI_INVENTORY, CHANGELOG, HANDOFF y módulos refinados | Implementación documentada; evaluación formal de usabilidad por consolidar |
| Validación mediante mediciones reales | El Word la plantea; TESTING registra pruebas de software y regresión | **NO CUMPLIDO — decisión tomada (2026-12-02): se declara como limitación explícita**, ver sección 10 |
| Personalización de análisis, modelos y salidas | Formularios, selección de materiales, objetos, Sabine/Eyring, parámetros de inteligibilidad y PDF | Cumplimiento parcial: los parámetros de entrada sí son personalizables; no existe selección entre modelos de cálculo alternativos (Sabine y Eyring se calculan siempre ambos) ni más de un formato de salida (solo PDF) |

Este estado es deliberadamente conservador: diferencia funcionamiento documentado de cumplimiento académico demostrado.

## 7. Regla para futuras actualizaciones del Word

Antes de insertar texto nuevo en el manuscrito:

1. identificar el capítulo y afirmación que se quiere actualizar;
2. citar la fuente técnica o evidencia del repositorio;
3. confirmar si se trata de una decisión, una implementación o un resultado probado;
4. comprobar si el cambio altera objetivos, metodología, resultados o conclusiones;
5. revisar con el equipo académico;
6. actualizar figuras, tablas, referencias cruzadas y bibliografía asociadas.

## 8. Extensiones futuras del proyecto

Existe una propuesta técnica de extensión móvil (Android/iOS), evaluada el
2026-11-29 y documentada en
`docs/01_Arquitectura_y_Desarrollo/FUTURE_MOBILE_APPLICATION.md`. **No está
implementada, no modifica los objetivos del trabajo de grado y no debe
presentarse como funcionalidad existente.** Se recomienda mencionarla
brevemente en el capítulo de Recomendaciones o Trabajo Futuro del Word,
cuando ese capítulo se redacte, remitiendo al documento técnico en vez de
repetir su contenido aquí.

## 9. Gobernanza de las decisiones D-019 y D-020

Los autores confirman (2026-12-02) que D-019 (clasificación operativa de
seis niveles de %ALCons) y D-020 (umbral de transición 3,16 × Dc) son
**decisiones internas del equipo de desarrollo**, contrastadas contra la
literatura académica disponible en línea en el momento de tomarlas
(ver `docs/02_Modelo_Acustico_y_Datos/ALCONS_CLASSIFICATION_REVIEW.md`),
pero **todavía no avaladas formalmente por el director del trabajo de
grado**. Se documentan con esa precisión exacta — "decisión operativa del
equipo, validada contra fuentes académicas disponibles, pendiente de aval
formal del director" — y no como "decisión aprobada" a secas, hasta que
el director las revise explícitamente.

## 10. Decisión sobre el Objetivo Específico 3 (validación mediante mediciones reales)

**Decisión tomada por los autores el 2026-12-02:** no existe acceso a un
sonómetro ni a otro instrumento de medición acústica antes de la fecha de
sustentación (ventana estimada de 1 a 2 meses desde esta fecha). Se evaluaron
las cuatro alternativas de la consulta de viabilidad previa:

- **Alternativa A** (contraste con Rodríguez y Jimeno, 2020): viable, pero
  no constituye validación experimental — ninguno de los dos trabajos tiene
  mediciones físicas (ver §4.6 y §4.7). Útil como verificación cruzada, con
  el matiz de que el Documento Base de 2020 tiene errores de cálculo
  conocidos (§4.7), así que no debe tratarse como referencia incuestionable.
- **Alternativa B** (nuevas mediciones): **descartada** — no hay acceso a
  instrumentos en el plazo disponible.
- **Alternativa C** (contraste con estudios independientes publicados):
  disponible solo como referencia de rango, no como validación directa
  (aulas distintas, geometría distinta).
- **Alternativa D** (declarar la limitación): **decisión adoptada.**

El Objetivo Específico 3 **no se modifica en su redacción**, por instrucción
expresa de los autores. Se documentará en el capítulo de Conclusiones del
Word como una limitación explícita, con el siguiente encuadre recomendado:
*"El software fue verificado matemáticamente contra las formulaciones de
referencia de Sabine, Eyring y Peutz, y sometido a pruebas funcionales con
los datos reales de las 23 aulas del Bloque H. La validación mediante
mediciones acústicas con instrumentos no se realizó por falta de acceso a
equipos de medición dentro del plazo del proyecto, y queda como
recomendación de trabajo futuro."*

### 10.1 Dependencia nueva identificada: evaluación de usabilidad (Objetivo 2)

Los autores confirman que sí podrían conseguir participantes reales para
una evaluación de usabilidad (tareas + SUS, ver la consulta de viabilidad
anterior) antes de sustentar, **pero esto depende de contar primero con un
ejecutable distribuible del software** (hoy no existe — el proyecto está en
"Estado A: solo ejecutable desde código fuente", confirmado en el checkpoint
MVP). Esta es una dependencia nueva, no resuelta en esta actualización:
empaquetar un ejecutable es trabajo adicional no trivial dentro del mismo
plazo de 1-2 meses, y su priorización queda pendiente de que los autores la
confirmen explícitamente frente a terminar los capítulos de Resultados y
Conclusiones.

## 11. Informe de transferencia — para quien continúe sin esta conversación

Resumen de estado a 2026-12-02, para que un colaborador nuevo (con una
sesión de Claude propia) entienda dónde está el proyecto sin depender de
ningún historial de chat:

**Resuelto y documentado:**
- Procedencia de la geometría, materiales y coeficientes de absorción de
  las 23 aulas (`ACOUSTIC_DATA_CATALOG.md` §1.1).
- El umbral 3,16 × Dc (D-020) y la clasificación de 6 niveles (D-019) son
  el criterio vigente del software — pendientes de aval del director, no
  de corrección técnica (§9).
- El Objetivo 3 se declara como limitación, no se reformula (§10).
- El tablero Kanban del Word es evidencia real (§5).
- `proyectoGradoSoftware.docx` y el Documento Base de 2020 están ahora en
  `Academico/` dentro de este mismo repositorio — cualquier sesión de
  Claude que trabaje sobre este repo tiene acceso a ambos.

**Pendiente, en orden de prioridad:**
1. Redactar en el Word las Fases de Implementación, Prueba e Implementación
   Final, y los capítulos de Conclusiones y Recomendaciones (ver
   `CHAPTER_MAPPING.md`).
2. Corregir en el Word las 9 discrepancias puntuales ya identificadas
   (umbral de Peutz, nombres de módulo, sexta categoría de clasificación,
   descripción de Ayuda, fecha de portada — ver `CHAPTER_MAPPING.md` y §4).
3. Decidir si se prioriza empaquetar un ejecutable para habilitar la
   evaluación de usabilidad (§10.1), o si también queda como trabajo futuro.
4. Aplicar el formato ICONTEC NTC 1486:2022 definido en
   `ACADEMIC_STANDARDS.md` al documento final.
5. Verificar con el director D-019 y D-020 antes de la sustentación.

**No hacer sin autorización expresa de los autores:** modificar objetivos,
cambiar la metodología retrospectivamente, sobrescribir el Word maestro sin
copia de respaldo, o presentar la extensión móvil (`FUTURE_MOBILE_APPLICATION.md`)
como funcionalidad implementada.

Este documento es una matriz de trabajo. No reemplaza ni modifica el Word académico.
