import sys, json; sys.path.insert(0,'.')
from gdoc import *
src=sys.argv[1]
d,tab=load(src); P=paragraphs(tab)
body=[p for p in P if p['cell'] is None]
reqs_by_start=[]   # (sort_key, [reqs])
def add(start, reqs): reqs_by_start.append((start, reqs))
def edit(old,new):
    p=find(P,old); r,_=diff_ops(p,new); add(p['start'],r); return p
def cell(table_anchor_text, r, c, new):
    anc=[p for p in P if p['cell'] and p['text']==table_anchor_text]
    assert len(anc)==1, (table_anchor_text,len(anc))
    t=anc[0]['cell'][0]
    ps=[p for p in P if p['cell'] and p['cell']==(t,r,c)]
    assert len(ps)==1
    rr,_=diff_ops(ps[0],new); add(ps[0]['start'],rr)
def delpars(first_text, last_text, after=0):
    a=[p for p in body if p['text']==first_text and p['start']>after][0]
    b=[p for p in body if p['text']==last_text and p['start']>=a['start']][0]
    add(a['start'],[{'deleteContentRange':{'range':{'startIndex':a['start'],'endIndex':b['end']}}}])
    return a,b
def append(p, text):
    vis=[(c,i) for c,i,f in p['chars'] if f=='' and c!='\n']
    add(p['start']+0.5,[{'insertText':{'location':{'index':vis[-1][1]+1},'text':text}}])

ch7=[p for p in body if p['text']=='METODOLOGÍA'][0]; ch8=[p for p in body if p['text']=='RESULTADOS Y DESARROLLO'][0]
assert ch7['style']=='HEADING_1'

INTRO=("Este capítulo describe cómo se desarrolló el trabajo. Primero caracteriza la investigación (7.1), establece la unidad de análisis y las fuentes de datos (7.2) y operacionaliza las variables que el software recibe, calcula y entrega (7.3). Después presenta el diseño metodológico (7.4), que articula el método de solución de problemas IDEAL con un proceso de desarrollo incremental organizado en cinco fases, y explica qué se hizo en cada fase, con qué técnicas y con qué finalidad. Los productos de cada fase se presentan en el capítulo 8.")
append(ch7, "\n"+INTRO)

# 7.1
edit("Una investigación puede clasificarse según varios criterios: su propósito, el tipo de datos que usa, el alcance de sus resultados, su diseño y el razonamiento que sigue"+FN+". Este trabajo no corresponde a un solo tipo, sino que combina varios, cada uno referido a un criterio distinto. La Tabla 1 resume esa clasificación y la forma en que cada tipo se aplica en el proyecto.",
     "Una investigación puede clasificarse según varios criterios. Hernández Sampieri, Fernández Collado y Baptista Lucio la caracterizan por su enfoque, su alcance y su diseño, y asocian el enfoque cuantitativo con un razonamiento deductivo"+FN+"; el Manual de Frascati, por su parte, distingue según su propósito la investigación básica, la aplicada y el desarrollo experimental. Este trabajo no corresponde a un solo tipo, sino que combina varios, cada uno referido a un criterio distinto. La Tabla 1 resume esa clasificación y la forma en que cada tipo se aplica en el proyecto.")
T1="Criterio"
cell(T1,1,2,"Se orienta a un objetivo práctico: usa conocimiento acústico existente para construir una herramienta que estima las condiciones acústicas de las aulas sin equipos de medición.")
cell(T1,3,1,"Descriptivo")
cell(T1,3,2,"Especifica las condiciones acústicas estimadas de cada tipo de aula y las compara con criterios de referencia (NTC 4595:2025 y BB93) y con la escala de valoración del %ALCons, sin buscar relaciones causales entre variables.")
edit("El carácter tecnológico del trabajo implica que su producto principal es una herramienta: un software de escritorio que integra los modelos de cálculo, una interfaz gráfica y una fuente de datos, pensado para que docentes, ingenieros y administradores de planta física puedan evaluar un aula sin conocimientos avanzados de acústica.",
     "El carácter aplicado y tecnológico del trabajo implica que su producto principal es una herramienta: un software de escritorio que integra los modelos de cálculo, una interfaz gráfica y una fuente de datos, dirigido, como se estableció en la delimitación del problema (2.2), a docentes, estudiantes y responsables de la gestión de espacios sin formación en acústica, y a técnicos que requieran una primera aproximación a las condiciones de un aula. El enfoque cuantitativo y el diseño no experimental determinan, a su vez, la forma de obtener los resultados: el software no mide, sino que estima los parámetros acústicos con modelos de predicción a partir de los datos registrados de cada aula.")
# 7.2
edit("La unidad de análisis es el tipo de salón. Las aulas del Bloque H de la Universidad del Atlántico se agrupan en 23 tipos que comparten dimensiones, materiales y mobiliario, de acuerdo con el levantamiento de Rodríguez Barraza y Jimeno Martínez. No se tomó una muestra: el software incluye los 23 tipos registrados, y el usuario puede además ingresar los datos de cualquier otra aula.",
     "La unidad de análisis es el tipo de salón. Las 63 aulas del Bloque H de la Universidad del Atlántico se agrupan en 23 tipos que comparten dimensiones, materiales y mobiliario, de acuerdo con el levantamiento de Rodríguez Barraza y Jimeno Martínez. No se tomó una muestra: el software incluye los 23 tipos registrados, y el usuario puede además ingresar los datos de cualquier otra aula.")
TEC_OLD="Las técnicas empleadas fueron la revisión documental, el análisis de datos secundarios, la modelación matemática, el desarrollo de software y las pruebas de software. Como instrumentos se usaron el lenguaje Python con sus bibliotecas, Qt Designer, el sistema de control de versiones Git con un repositorio en GitHub, un tablero Kanban para la gestión de tareas y una hoja de cálculo de referencia para la verificación de los resultados."
edit(TEC_OLD,
     "Los resultados del software dependen de la calidad de estas fuentes, porque las reproduce tal como fueron registradas; su procedencia se examina con los datos de partida, en 8.2.1.4.\n"
     "Para obtener y procesar esta información se emplearon cinco técnicas: la revisión documental, para seleccionar los modelos de cálculo y los criterios de referencia; el análisis de datos secundarios, para estructurar el levantamiento de las aulas y la tabla de coeficientes; la modelación matemática, para expresar el cálculo como una secuencia de ecuaciones; el desarrollo de software, para implementar esa secuencia, y las pruebas de software, para comprobar su funcionamiento. Como instrumentos se usaron el lenguaje Python con sus bibliotecas, Qt Designer, el sistema de control de versiones Git con un repositorio en GitHub y un tablero Kanban para la gestión de tareas. Para la verificación matemática se prevé, además, una hoja de cálculo de referencia elaborada de forma independiente del código (7.4.3.4).")
# 7.3
edit("La Tabla 2 presenta las variables del estudio, su papel en el cálculo y la ecuación del marco teórico con que se obtienen. Las variables de entrada describen el aula; las derivadas se calculan a partir de ellas, y las de salida son los resultados que el software entrega al usuario.",
     "La Tabla 2 presenta las variables del estudio, su papel en el cálculo y la ecuación del marco teórico con que se obtienen. Las variables de entrada describen el aula y provienen del levantamiento o del usuario; los parámetros son valores fijos adoptados por el proyecto; las derivadas se calculan a partir de las anteriores, y las de salida son los resultados que el software entrega al usuario.")
T2="Definición operacional"
cell(T2,13,4,"Ecuaciones (8) y (9)")
cell(T2,14,4,"Escala de 6.1.5, adaptada de Carrión")
t2start=[p for p in P if p['cell'] and p['text']==T2][0]['cell'][0]
f2=min([p for p in body if p['text']=='Fuente: elaboración propia' and p['start']>t2start], key=lambda p:p['start'])
append(f2,"\nEsta tabla enlaza el marco teórico con el software: cada variable de entrada corresponde a un campo de los formularios o a un dato del levantamiento, cada variable derivada a un paso del modelo de cálculo y cada variable de salida a un elemento de la pantalla de resultados o del reporte en PDF. Esa correspondencia es la que se comprueba en la verificación matemática (7.4.3.4).")
# 7.4
edit("MARCO METODOLÓGICO INTEGRADO","DISEÑO METODOLÓGICO")
edit("El proyecto no siguió una sola metodología, sino cuatro marcos que actúan en niveles distintos y se complementan:",
     "El diseño metodológico organiza el trabajo en tres niveles que responden a preguntas distintas y se apoyan entre sí. El primero es el de la investigación, descrito en los numerales 7.1 a 7.3, que define qué se estudia, con qué datos y mediante qué variables. El segundo es el de la solución del problema, guiado por el método IDEAL (7.4.1), que orienta el trabajo desde la identificación del problema hasta la evaluación de lo logrado. El tercero es el de la construcción del producto, a cargo de un proceso de desarrollo incremental (7.4.2) organizado en cinco fases (7.4.3), cuya ejecución se gestionó con un tablero Kanban y se controló con el repositorio de código.")
delpars("El enfoque de investigación (7.1) define qué se estudia y con qué tipo de datos.",
        "El patrón Modelo-Vista-Controlador (MVC), descrito en el numeral 6.1.7, define cómo se estructura el código del producto.")
P2_74="Los niveles se relacionan por concreción progresiva. El enfoque cuantitativo y las variables de la Tabla 2 fijan los datos que el software debe recibir y los resultados que debe producir; los pasos de IDEAL establecen la lógica general de la solución, y cada paso se materializa en una o varias fases del desarrollo, en las que se generan productos concretos: requisitos, diseño, código, pruebas y documentación. El patrón Modelo-Vista-Controlador (6.1.7) no constituye un nivel metodológico adicional, sino la decisión de arquitectura que se adoptó en la fase de diseño para organizar el código. La Figura 1 muestra esta articulación y los objetivos específicos a los que contribuye cada fase."
edit("Cada marco responde a una pregunta diferente: el enfoque, a qué se investiga; IDEAL, cómo se resuelve el problema; las fases, en qué orden se construye la solución; y MVC, cómo se organiza el software. La figura siguiente muestra cómo se articulan.", P2_74)
OE_P=("Cada objetivo específico (OE) del capítulo 4 se atiende en fases determinadas, aunque no todos sus componentes forman parte del procedimiento ejecutado. El OE1, desarrollar algoritmos de cálculo acústico para determinar el tiempo de reverberación y la inteligibilidad de la palabra, se aborda en la fase de análisis, donde se seleccionan y formulan los modelos, y en la de implementación, donde se programan, y se comprueba en la fase de pruebas y verificación. El OE2, diseñar una interfaz de usuario intuitiva, amigable y accesible, se concreta en las fases de diseño e implementación; su facilidad de uso se evalúa con la prueba de usabilidad prevista en la fase de pruebas y verificación. El OE3 plantea validar el software mediante mediciones reales y generar un informe técnico sobre su usabilidad y precisión: el procedimiento comprende la verificación matemática y la prueba de usabilidad, pero no incluye mediciones en sitio, de modo que el componente de validación con mediciones reales no se atiende con esta metodología (6.1.6). El OE4 plantea permitir la personalización del análisis acústico ajustando parámetros, modelos de cálculo y formatos de salida: la fase de implementación atiende el ajuste de los parámetros del aula, mientras que el software calcula siempre con los modelos de Sabine y Eyring y entrega sus resultados en formato PDF. Las Tablas 3 y 4 detallan estas correspondencias, y el estado de cada objetivo se presenta en el capítulo 8.")
ph=[p for p in body if p['text'].startswith('[Figura por elaborar en PlantUML. Marco metodológico integrado')][0]
vis=[(c,i) for c,i,f in ph['chars'] if f=='' and c!='\n']
add(ph['start'],[{'deleteContentRange':{'range':{'startIndex':vis[0][1],'endIndex':vis[-1][1]+1}}},
                 {'insertText':{'location':{'index':vis[0][1]},'text':"Figura 1. Diseño metodológico del proyecto\n\nFuente: elaboración propia\n"+OE_P}}])
# 7.4.1
edit("En este proyecto, IDEAL se aplicó de forma transversal, como guía para todo el trabajo, y no como una fase más. La Tabla 3 relaciona cada paso con la forma en que se aplicó, con las fases del desarrollo y con los objetivos específicos (OE) del capítulo 4.",
     "En este proyecto, IDEAL se aplicó de forma transversal, como guía para todo el trabajo, y no como una fase más. La Tabla 3 relaciona cada paso con la forma en que se aplicó, con las fases del desarrollo y con los objetivos específicos.")
T3="Pregunta orientadora"
cell(T3,4,2,"Se programaron los módulos de cálculo, la interfaz, la base de datos de los 23 tipos de salón, los reportes en PDF y los criterios de referencia.")
cell(T3,5,2,"Comprende la verificación matemática de los cálculos, las pruebas del software y la prueba de usabilidad; los errores encontrados devuelven el trabajo a los pasos anteriores.")
cell(T3,5,4,"OE1, OE2 y OE3")
t3start=[p for p in P if p['cell'] and p['text']==T3][0]['cell'][0]
f3=min([p for p in body if p['text']=='Fuente: elaboración propia' and p['start']>t3start], key=lambda p:p['start'])
append(f3,"\nEl carácter cíclico del método se manifestó durante el proyecto. En la etapa de ajustes, la revisión del código frente a las ecuaciones del marco teórico y a los datos de partida, que corresponde al paso de logros, identificó inconsistencias en el cálculo de la distancia crítica y en los nombres de algunos materiales; esos hallazgos devolvieron el trabajo a los pasos de definición y actuación, en los que se definieron las correcciones descritas en 8.2.4.2.")
# 7.4.2
edit("El software se construyó de forma incremental: cada versión agregó funciones a la anterior y se revisó antes de continuar. Primero se implementó el cálculo del tiempo de reverberación, luego la inteligibilidad, la base de datos de los 23 tipos de salón, los reportes en PDF y los criterios de referencia. Este modo de trabajo intercala la especificación, el desarrollo y la validación, y es la base de los métodos ágiles"+FN+".",
     "El software se construyó de forma incremental: cada versión agregó funciones a la anterior y se revisó antes de continuar. Este modo de trabajo intercala la especificación, el desarrollo y la evaluación de cada versión, en lugar de tratarlas como etapas separadas, y es la base de los métodos ágiles"+FN+". Sommerville denomina validación a esa evaluación; en este documento, sin embargo, el término se reserva para la comparación con mediciones en sitio (6.1.6), por lo que la evaluación de cada incremento se entiende como revisión y prueba.")
edit("El trabajo se realizó en pareja, sin una división estricta de roles, con revisiones periódicas del director del proyecto. Las tareas se gestionaron en un tablero Kanban con tres columnas, «Por hacer», «En proceso» y «Completado» (Figura 1), que permitió ver en todo momento qué estaba pendiente y qué se había terminado. La primera versión funcional del software se desarrolló en un periodo cercano a tres meses, durante el cual el tablero se usó de forma continua; después el proyecto tuvo una pausa y se retomó en una etapa de ajustes y mejoras.",
     "El trabajo se realizó en pareja, sin una división estricta de roles, con revisiones periódicas del director del proyecto, y transcurrió en dos etapas separadas por una pausa. En la primera se construyó la versión funcional del software: primero el cálculo del tiempo de reverberación, luego la inteligibilidad, la base de datos de los 23 tipos de salón y los reportes en PDF. Esa etapa duró un periodo cercano a tres meses, y su resultado quedó registrado en el repositorio entre el 20 y el 25 de abril de 2025. El proyecto se retomó el 29 de agosto de 2026 en una etapa de ajustes y mejoras, que corrigió defectos, reorganizó la interfaz y los reportes, e incorporó los criterios de referencia del tiempo de reverberación y la escala de valoración del %ALCons (8.2.3). La Figura 2 sitúa en el tiempo los hitos registrados de ambas etapas.\n"
     "Figura 2. Línea de tiempo del proyecto con los hitos registrados\n\nFuente: elaboración propia, con base en el historial del repositorio del proyecto\n"
     "Las tareas se gestionaron en un tablero Kanban con tres columnas, «Por hacer», «En proceso» y «Completado» (Figura 3), que permitió ver en todo momento qué estaba pendiente y qué se había terminado; durante la primera etapa el tablero se usó de forma continua. El control de los cambios se apoyó en Git: cada modificación quedó registrada en el historial del repositorio y, en la etapa de ajustes, las decisiones técnicas que afectaban el comportamiento del software se documentaron con un identificador, su fundamento y su estado (8.2.3.2), de modo que cada cambio puede rastrearse hasta su justificación.")
edit("[Pendiente: precisar las fechas de la primera etapa, de la pausa y de la etapa de ajustes, y si el tablero Kanban se retomó en esa etapa.]",
     "[Pendiente: precisar la fecha de inicio de la primera etapa y si el tablero Kanban se retomó en la etapa de ajustes. Las demás fechas se tomaron del historial del repositorio.]")
edit("Figura \ue907. Tablero Kanban para desarrollo del software","Figura 3. Tablero Kanban del desarrollo del software")
# 7.4.3
T4="Técnicas y herramientas"
cell(T4,2,3,"Patrón MVC; Qt Designer; diagramas de arquitectura y de navegación")
cell(T4,2,4,"Arquitectura; ventanas diseñadas en Qt Designer; diagramas")
cell(T4,4,2,"Pruebas de regresión; verificación matemática frente a cálculos de referencia; pruebas unitarias y de integración; prueba de usabilidad con usuarios")
cell(T4,4,3,"Comparación de resultados entre versiones; hoja de cálculo de referencia; pruebas automatizadas en Python; prueba con usuarios")
cell(T4,4,5,"OE1, OE2 y OE3")
g=[p for p in body if p['text'].startswith('[Figura por elaborar en PlantUML. Cronograma')][0]
add(g['start'],[{'deleteContentRange':{'range':{'startIndex':g['start'],'endIndex':g['end']}}}])
an=[p for p in body if p['text'].startswith('Se revisó la literatura técnica y normativa del capítulo 6')][0]
append(an," Su propósito fue traducir el problema en un conjunto delimitado de requisitos y en un modelo de cálculo explícito, de modo que las fases siguientes partieran de una especificación clara.")
edit("Los módulos se programaron en el orden descrito en 7.4.2: cálculo del tiempo de reverberación con Sabine y Eyring, inteligibilidad con el %ALCons, base de datos de los 23 tipos de salón, reportes en PDF y criterios de referencia. Se programaron además los formularios para ingresar materiales y objetos, y validaciones que impiden, por ejemplo, que el área de las puertas y ventanas supere la de la superficie que las contiene. La figura siguiente muestra el recorrido de una evaluación entre las tres capas del software.",
     "Los módulos se programaron en el orden descrito en 7.4.2: en la primera etapa, el cálculo del tiempo de reverberación con Sabine y Eyring, la inteligibilidad con el %ALCons, la base de datos de los 23 tipos de salón y los reportes en PDF; en la etapa de ajustes, los criterios de referencia. Se programaron además los formularios para ingresar materiales y objetos, y validaciones que impiden, por ejemplo, que el área de las puertas y ventanas supere la de la superficie que las contiene. La Figura 4 muestra el recorrido de una evaluación entre las tres capas del software.")
edit("Figura \ue907. Diagrama de proceso general de la arquitectura MVC del software acústico","Figura 4. Diagrama de proceso general de la arquitectura MVC del software acústico")
# 7.4.3.4
edit("Esta fase comprueba dos aspectos distintos: que el software resuelve correctamente las ecuaciones que implementa, lo que corresponde a la verificación"+FN+", y que los usuarios pueden manejarlo sin dificultad, lo que corresponde a la usabilidad. La validación experimental, que exigiría medir el tiempo de reverberación en las aulas, queda fuera del alcance, como se explicó en 6.1.6. La Tabla 5 describe las pruebas previstas, su criterio de aceptación y su estado.",
     "Esta fase comprueba dos aspectos distintos: que el software resuelve correctamente las ecuaciones que implementa, lo que corresponde a la verificación"+FN+", y que los usuarios pueden manejarlo sin dificultad, lo que corresponde a la usabilidad. La validación experimental, que exigiría medir el tiempo de reverberación en las aulas, queda fuera del alcance, como se explicó en 6.1.6. La Tabla 5 describe las pruebas, su procedimiento, su criterio de aceptación y su estado.")
T5="Qué se comprueba"
cell(T5,2,4,"En preparación; existen ocho pruebas automatizadas de los criterios de referencia del TR, que se ejecutan sin fallas")
cell(T5,4,3,"Por definir antes de aplicar la prueba")
er=[p for p in body if p['text']=="Los errores que se detecten se registran, se corrigen y se vuelven a probar antes de la entrega, de acuerdo con el último paso del método IDEAL."][0]
append(er," La Figura 5 resume el procedimiento de verificación que se aplica a cada tipo de salón.\nFigura 5. Procedimiento de verificación matemática de cada tipo de salón\n\nFuente: elaboración propia")
a=[p for p in body if p['text'].startswith('[Figura por elaborar en PlantUML, que reemplaza la figura actual')][0]
oldcap=[p for p in body if p['start']>a['start'] and p['text'].startswith('Figura ')][0]
fu=[p for p in body if p['start']>oldcap['start'] and p['text'].startswith('Fuente:')][0]
assert fu['start']-a['start']<500, fu['start']-a['start']
add(a['start'],[{'deleteContentRange':{'range':{'startIndex':a['start'],'endIndex':fu['end']}}}])

# sanity: all within chapter 7
for s,_ in reqs_by_start: assert ch7['start']<=s<ch8['start'], s
reqs=[]
for s,r in sorted(reqs_by_start,key=lambda x:-x[0]): reqs+=r
json.dump(reqs,open('batch_a2.json','w'),ensure_ascii=False)
print(len(reqs),'requests; revision',d['revisionId'])
