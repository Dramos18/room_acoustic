# Extensión móvil de Room Acoustic — propuesta técnica y académica

**Estado de este documento: propuesta de planificación, no implementada.**
Nada de lo descrito aquí existe todavía en el repositorio ni en el software en
ejecución. No es una funcionalidad del proyecto actual, no forma parte de los
objetivos aprobados del trabajo de grado y no debe citarse como trabajo
realizado. Su único propósito es dejar preparada, con rigor técnico, la
decisión de si — y cómo — extender Room Acoustic a Android e iOS en una fase
posterior a la sustentación.

**Origen:** consulta de viabilidad realizada el 2026-11-29 dentro del mismo
hilo de trabajo que reorganizó `docs/` y revisó la alineación académica del
proyecto. Las cifras de costos, plazos y estado de las tecnologías citadas se
verificaron en esa fecha mediante búsqueda directa en fuentes oficiales
(Google, Apple, Qt/PySide6, Kivy) y deben revalidarse antes de activar
cualquier fase de este plan, porque los precios y el estado de madurez de
los frameworks móviles cambian con el tiempo.

**Relación con el trabajo de grado:** se recomienda mencionar esta extensión,
de forma breve, en el capítulo de Recomendaciones o Trabajo Futuro del
documento académico (`Academico/proyectoGradoSoftware.docx`), una vez ese
capítulo se redacte. Este documento técnico es la fuente de esa mención, no
su reemplazo; la decisión de cuánto y cómo citarlo en el Word corresponde al
autor y al director del trabajo de grado.

---

## 1. Alcance de esta propuesta

Room Acoustic es, hoy, una aplicación de escritorio en Python/PySide6 con
arquitectura MVC+S, que calcula tiempo de reverberación (Sabine, Eyring) e
inteligibilidad del habla (%ALCons, modelo de Peutz), consulta una base de
23 tipos de aula del Bloque H, y genera reportes en PDF. Esta propuesta
evalúa cómo llevar esas mismas capacidades a dispositivos móviles **sin
duplicar ni divergir** la lógica acústica que ya existe, verificada y
documentada en `docs/02_Modelo_Acustico_y_Datos/`.

No se evalúa aquí si la extensión móvil es deseable — esa decisión ya se
tomó en la consulta previa: **no ahora**, porque el trabajo de grado tiene
pendientes más urgentes (cierre del Objetivo 3, capítulos de Resultados).
Lo que sí se deja resuelto es *cómo* se haría, con el detalle suficiente
para que retomarlo en el futuro no implique partir de cero.

---

## 2. Arquitectura propuesta: separar el motor acústico de la interfaz

### 2.1 Problema que resuelve

Hoy, `Modelo/calculoRT2.py` y `Modelo/alcons2.py` son módulos Python puros
(sin ninguna dependencia de PySide6), pero viven dentro del mismo árbol de
código que la interfaz de escritorio. Si una futura app móvil copiara estos
archivos manualmente, cualquier corrección posterior en el escritorio
tendría que replicarse a mano en el móvil — exactamente el riesgo de
divergencia que el proyecto ya evitó una vez con D-019/D-020 (una sola
fuente de verdad para la clasificación de %ALCons).

### 2.2 Propuesta

Extraer a un paquete Python independiente, **`room_acoustic_core`**, sin
ninguna dependencia de interfaz gráfica:

```
room_acoustic_core/
├── modelo/
│   ├── calculoRT2.py          # Sabine, Eyring, absorción, bandas
│   └── alcons2.py             # AlconsCalculator (Peutz), D-019, D-020
├── datos/
│   ├── salones.py             # Los 23 perfiles del Bloque H
│   └── excel.py               # Carga de coeficientes de absorción
└── __init__.py
```

El software de escritorio actual (`Vista/`, `Controlador/`) importaría este
paquete exactamente como importa `Modelo/`/`Datos/` hoy — el cambio es de
**ubicación e empaquetado**, no de contenido. No se propone tocar una sola
fórmula, constante ni estructura de datos en esta migración.

Una futura app móvil (Android, y más adelante iOS) importaría el **mismo**
paquete, publicado como dependencia instalable (por ejemplo, vía un índice
privado o incluido directamente en el repositorio de la app móvil mediante
un submódulo o una copia versionada del paquete — a decidir cuando se
active esta fase).

### 2.3 Riesgo de esta migración

Bajo. Es mover archivos y ajustar `imports`, no reescribir lógica. El
procedimiento recomendado, cuando se active: (1) crear el paquete con los
archivos movidos tal cual; (2) correr la batería de regresión de los 23
salones (ver `docs/05_Calidad_y_Validacion/TESTING.md`) contra el resultado
anterior a la migración, confirmando cero diferencias numéricas; (3) ajustar
los `imports` en `Vista/`/`Controlador/`; (4) repetir la regresión. Ningún
paso de este procedimiento se ha ejecutado todavía.

---

## 3. Estrategia de reutilización de los modelos y los datos

| Componente | Qué se reutiliza | Qué cambia | Qué no cambia nunca |
|---|---|---|---|
| Sabine / Eyring (`calculoRT2.py`) | El archivo completo, sin editar | Su ubicación (pasa a `room_acoustic_core/modelo/`) | Las ecuaciones, las bandas de frecuencia, los casos límite (absorción nula, dominio del logaritmo) |
| Peutz / %ALCons (`alcons2.py`) | El archivo completo, sin editar | Su ubicación | El umbral 3,16·Dc (D-020), la clasificación de 6 niveles (D-019) |
| 23 aulas del Bloque H (`salones.py`) | El archivo completo, sin editar | Su ubicación | Las dimensiones, materiales y objetos de cada perfil |
| Coeficientes de absorción (Excel) | La lógica de carga (`excel.py`) | El formato de distribución en móvil (Android/iOS no acceden a rutas de archivo de escritorio igual que Linux) — en el futuro, probablemente empaquetar los coeficientes como recurso embebido en la app en vez de un `.xlsx` externo | El contenido de los coeficientes |
| Generación de PDF (`reportePDF.py`, ReportLab) | La lógica de armado del reporte | Nada en Android (ReportLab es Python puro, instala igual); en iOS, pendiente de confirmar viabilidad (ver sección 7) | El contenido y la estructura del reporte |
| Interfaz (`Vista/*.ui`, `.py` generados) | Nada directamente | Se diseña de nuevo, para táctil | El lenguaje visual (paleta, tipografía) puede inspirar la versión móvil, pero los widgets de Qt Designer no son reutilizables tal cual |

La idea central, repetida a propósito: **todo lo que es matemática y datos
se mueve sin tocar; todo lo que es interfaz se construye de nuevo**. Esta
separación es, en sí misma, la razón de ser de la propuesta del punto 2.

---

## 4. Comparación de tecnologías para Android e iOS

Evaluadas en la consulta de viabilidad del 2026-11-29, verificadas contra
fuentes oficiales (Qt/PySide6, documentación de Kivy, páginas de Google
Play y Apple Developer):

| Criterio | PySide6 (Qt ≥ 6.12) | Kivy | Flutter | React Native |
|---|---|---|---|---|
| Reutiliza `room_acoustic_core` sin reescribir | Directo | Directo | No — reescritura en Dart | No — reescritura en JS/TS |
| Android | Maduro desde Qt 6.6 (`pyside6-android-deploy`) | Maduro (Buildozer, años de uso en producción) | Excelente | Excelente |
| iOS | Soporte **nuevo** desde Qt 6.12; sin ruedas de PyPI para extensiones en C (bloquea `matplotlib`/`pandas` tal cual); sin soporte de simulador, solo dispositivo físico | Mantenimiento incierto — última actividad documentada de `kivy-ios` en 2024-2025; existe un sucesor (`kivyforge`) en fase temprana | El más maduro de los cuatro para iOS | Muy maduro |
| Curva de aprendizaje para este equipo | Baja (ya se domina Qt/PySide6) | Media (widgets distintos) | Alta (lenguaje nuevo) | Alta (lenguaje nuevo) |
| Compilación/firma de iOS sin Mac propio | Posible vía GitHub Actions (runner macOS) o alquiler (MacinCloud, MacStadium), configuración propia | Igual, configuración propia | Codemagic (nivel gratuito, muy maduro) | Expo EAS Build (nivel gratuito, muy maduro) |
| Riesgo técnico general | Medio-alto (tecnología de iOS muy reciente) | Medio (Android sólido, iOS incierto) | Bajo | Bajo |

**Recomendación condicionada**, sin ambigüedad:

- **Si la extensión se retoma a corto/mediano plazo y solo para Android:**
  PySide6, reutilizando `room_acoustic_core` sin cambios. Es la opción de
  menor esfuerzo y menor riesgo para este equipo concreto.
- **Si en algún momento se decide ir en serio por iOS (publicación pública,
  no solo demostración):** evaluar una reescritura de la capa de interfaz
  (no del motor, que puede reexpresarse en Dart de forma directa porque las
  fórmulas son simples) en **Flutter**, por su madurez de publicación en
  ambas tiendas y su tooling de CI/CD sin necesidad de infraestructura
  propia.
- **No se recomienda** intentar PySide6 en iOS como primera opción: es
  demasiado reciente, sin ruedas para `matplotlib`/`pandas`, sin simulador,
  y sin suficiente documentación de comunidad todavía (a 2026-11-29).

---

## 5. Requisitos técnicos y de infraestructura

### 5.1 Para Android (alcanzable con los recursos actuales del equipo)

- El equipo de desarrollo actual (Linux/SteamOS) es suficiente.
- Android Studio + SDK (gratuitos).
- Un dispositivo Android real o el emulador incluido — no requiere compra.

### 5.2 Para iOS (requiere recursos que el equipo no tiene hoy)

- Un Mac con Xcode es **obligatorio** para compilar y firmar cualquier app
  de iOS, sin importar la tecnología elegida — es una política de Apple,
  no una limitación de PySide6/Kivy/Flutter en particular.
- Alternativas sin comprar un Mac: GitHub Actions con *runners* macOS
  (minutos gratuitos limitados, requiere construir el pipeline propio), o
  alquiler por horas/mes (MacinCloud, MacStadium).
- Pruebas: actualmente PySide6 en iOS **requiere dispositivo físico** (sin
  soporte de simulador); habría que conseguir acceso a un iPhone/iPad real,
  propio o prestado.
- Cuenta de Apple Developer Program (ver presupuesto).

---

## 6. Cronograma estimado

No se trata de un cronograma único, sino de tres horizontes evaluados por
separado, porque mezclarlos produce estimaciones poco realistas:

| Horizonte | Alcance realista | Plazo |
|---|---|---|
| Prototipo mínimo (Nivel 1) | Navegación + 1 módulo de cálculo real, solo Android | 5-7 días intensivos |
| Prototipo funcional ampliado (Nivel 2) | Tiempo de Reverberación + Inteligibilidad, con Base de Datos integrada, solo Android | 10-14 días intensivos |
| Aplicación completa (Nivel 3) | Los 4 módulos, Android **e** iOS, con PDF y gráficos equivalentes al escritorio | 6-10 semanas, como proyecto independiente con su propia planificación |

El salto de 14 días a 6-10 semanas no es un error de cálculo: refleja que
el Nivel 3 exige resolver iOS, gráficos nativos y generación de PDF en
plataformas distintas — cada uno de esos tres puntos es, por sí solo, una
fuente real de retrasos no triviales.

---

## 7. Presupuesto

Cifras verificadas el 2026-11-29 contra las páginas oficiales de Google y
Apple; la tasa de cambio (≈ COP 3.300 por USD 1, TRM del 18-nov-2026)
fluctúa y debe confirmarse el día en que se vaya a pagar.

| Concepto | USD | COP (aprox.) | Naturaleza |
|---|---|---|---|
| Prototipo o app funcional sin publicar (Niveles 1 y 2, Android) | US$ 0 | $ 0 | — |
| Publicar en Google Play | US$ 25 | ≈ $ 82.500 | Pago único |
| Publicar también en Apple App Store | + US$ 99/año | ≈ $ 326.700/año | **Recurrente**, se renueva automáticamente |
| Mantenimiento recurrente (si se mantiene publicación en iOS) | US$ 99/año | ≈ $ 326.700/año | Recurrente |
| Infraestructura de compilación de iOS sin Mac propio | US$ 0 (GitHub Actions, minutos gratuitos) a variable (alquiler por horas) | Variable | Opcional, depende de la vía elegida |

No se incluye costo de hosting ni de backend: Room Acoustic no lo necesita
— todo el cálculo es local, igual que en el escritorio.

---

## 8. Riesgos y limitaciones técnicas

| Riesgo | Severidad | Mitigación propuesta |
|---|---|---|
| `matplotlib`/`pandas` no tienen ruedas de PyPI para iOS vía PySide6 | Alto, específico de iOS | Para Android, verificar recetas de compilación disponibles antes de comprometer alcance; para iOS, sustituir el graficado por un widget nativo (Qt Charts) antes de intentar portar la gráfica tal cual |
| iOS sin soporte de simulador en PySide6 | Medio | Presupuestar acceso a un dispositivo físico antes de iniciar esa fase |
| Mantenimiento de `kivy-ios` incierto a 2026 | Medio (solo si se elige Kivy) | Revalidar el estado del proyecto (o de su sucesor `kivyforge`) inmediatamente antes de activar esta vía, no asumirlo vigente por este documento |
| Divergencia de resultados entre escritorio y móvil | Alto si no se gestiona | Resuelto por diseño en la sección 2 (un solo paquete `room_acoustic_core`) — el riesgo solo reaparece si alguien copia archivos a mano en lugar de reutilizar el paquete |
| Interfaz de escritorio no traducible 1:1 a táctil | Medio | Asumido desde el inicio: la interfaz móvil se diseña de nuevo, no se adapta |
| Publicación en tiendas confundida con "app lista" | Medio, de expectativas | Una app que compila no está lista para publicar: falta política de privacidad, capturas, cumplimiento de revisión de cada tienda |

---

## 9. Estrategia para mantener la paridad de resultados entre escritorio y móvil

El principio es simple y se deriva directamente de la arquitectura
propuesta: **si ambas plataformas consumen el mismo `room_acoustic_core`
sin copias ni bifurcaciones, la paridad de resultados es una consecuencia
estructural, no algo que haya que verificar manualmente cada vez que algo
cambie.**

Reglas operativas cuando se active esta fase:

1. Ninguna plataforma (escritorio o móvil) debe tener su propia copia de
   `calculoRT2.py`, `alcons2.py` o `salones.py`. Toda corrección se hace una
   sola vez, en el paquete compartido.
2. Cualquier cambio en `room_acoustic_core` dispara, antes de publicarse en
   cualquier plataforma, la misma batería de regresión de los 23 salones
   que ya usa este proyecto (ver `docs/05_Calidad_y_Validacion/TESTING.md`).
3. Las decisiones metodológicas documentadas (D-019, D-020) aplican por
   igual a ambas plataformas, porque viven en el mismo código, no en texto
   duplicado.

---

## 10. Pruebas de equivalencia propuestas entre plataformas

No se han ejecutado. Propuesta de procedimiento, para cuando exista una
app móvil real que probar:

1. Ejecutar `room_acoustic_core` sobre los 23 perfiles de `Datos/salones.py`
   en el escritorio y guardar los resultados (RT por banda, Tr MID, %ALCons,
   clasificación) como el conjunto de referencia — el mismo que ya se usa
   para la regresión entre commits de este proyecto.
2. Ejecutar la misma batería desde la app móvil (Android primero), con el
   mismo motor, y comparar resultado contra resultado.
3. Criterio de aceptación: diferencia numérica cero (no solo "dentro de una
   tolerancia") para RT y %ALCons, porque ambas plataformas corren la misma
   aritmética en Python — cualquier diferencia indicaría un error de
   integración, no una variación aceptable del modelo.
4. Si en el futuro iOS requiere reescribir el motor en otro lenguaje (por
   ejemplo, si se migra la interfaz a Flutter/Dart), el criterio cambia: ahí
   sí aplicaría una tolerancia numérica explícita, documentada y justificada,
   porque se estaría comparando dos implementaciones independientes de las
   mismas fórmulas, no la misma implementación en dos plataformas.

---

## 11. Recomendaciones para una evolución multiplataforma futura

1. Ejecutar primero la migración de bajo riesgo de la sección 2
   (`room_acoustic_core`) **aunque la app móvil no se construya todavía** —
   es la base que hace posible todo lo demás sin duplicar lógica, y no
   depende de decidir Android, iOS o ambos.
2. Si se retoma el proyecto móvil, empezar por el Nivel 1 (Android,
   prototipo mínimo) para validar la arquitectura con el menor riesgo
   posible, antes de comprometer tiempo en iOS.
3. No tomar la decisión de ir por iOS hasta no tener resuelto el acceso a
   un Mac (propio, alquilado o vía CI) y a un dispositivo físico de prueba.
4. Revalidar, antes de activar cualquier fase, el estado de las tecnologías
   citadas aquí (especialmente el soporte de PySide6 en iOS y el
   mantenimiento de `kivy-ios`/`kivyforge`): este documento registra el
   estado a 2026-11-29, que cambiará con el tiempo.
5. Mantener este documento actualizado solo cuando se tomen decisiones
   reales sobre esta extensión — no antes.
