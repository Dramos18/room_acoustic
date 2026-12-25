"""Modelo de materiales propuesto con fuentes citadas (verificación; no cambia el software).

Uso: python3 modelo_materiales_propuesto.py <repo> <salida_csv>
Toma la geometría y las áreas netas de la hoja de referencia (Componentes) y reemplaza
los coeficientes por los de MATERIALES (cada uno con su fuente). Calcula dos variantes
de mobiliario: A (silla rígida ensayada ISO 354, por unidad) y B (mobiliario = 5 % del
área de piso, guía ASA). Ver VALIDACION_COEFICIENTES.md, sección 6.
"""
import sys, math, openpyxl, importlib, io, contextlib
repo, out = sys.argv[1:3]
sys.path.insert(0, repo)
with contextlib.redirect_stdout(io.StringIO()):
    s = importlib.import_module('Datos.salones')
wb = openpyxl.load_workbook(f'{repo}/docs/05_Calidad_y_Validacion/verificacion/Hoja_referencia_23_tipos.xlsx', data_only=True)
F = range(6)
# material del software -> (descripción real, α por banda 125..4000, fuente)
MATERIALES = {
    'revoque de cal y arena': ('Revoque liso pintado sobre mampostería', [0.02, 0.02, 0.02, 0.03, 0.04, 0.04], 'Carrión 1998, Tabla 2.1, «Ladrillo revestido con yeso»'),
    'revoque rugoso': ('Revoque rugoso pintado', [0.03, 0.03, 0.03, 0.04, 0.05, 0.07], 'pyroomacoustics, «Brick wall, stuccoed with a rough finish»'),
    'hormigón rasado o monolítico': ('Baldosa cerámica con juntas de cemento', [0.01, 0.01, 0.01, 0.02, 0.02, 0.02], 'pyroomacoustics, «Ceramic tiles with a smooth surface»'),
    'hormigón rústico': ('Losa de concreto a la vista, marcas de formaleta', [0.02, 0.03, 0.03, 0.03, 0.04, 0.07], 'pyroomacoustics, «Rough concrete»'),
    'hormigón normal': ('Losa de concreto liso sin pintar', [0.01, 0.01, 0.02, 0.02, 0.02, 0.05], 'pyroomacoustics, «Smooth unpainted concrete»'),
    'cielorraso de placas de yeso 13 mm + espacio aire': ('Cielorraso de placas de yeso con cámara de aire', [0.20, 0.15, 0.10, 0.08, 0.04, 0.02], 'pyroomacoustics, «Plasterboard ceiling on battens with air space»'),
    'vidrio': ('Vidrio de ventana en marco de aluminio', [0.10, 0.05, 0.04, 0.03, 0.03, 0.03], 'pyroomacoustics, «Glass window»'),
    'parquet de madera sobre contrapiso': ('Tablero de melamina o acrílico (superficie dura)', [0.02, 0.02, 0.03, 0.03, 0.04, 0.05], 'pyroomacoustics, «Walls, hard surfaces average»'),
    'madera compensada sin cámara': ('Mesa del docente (sin dato por objeto; se conserva el valor actual)', [0.05, 0.06, 0.06, 0.10, 0.10, 0.10], 'Valor actual del software (FADU), POR VALIDAR'),
}
SILLA_A = [0.04, 0.02, 0.02, 0.03, 0.04, 0.02]   # SP 2017, informe 6P10120, ISO 354, m² por silla
ABIERTA = {1, 3, 9, 14}                           # según Anexo 3 del estudio 2020 (POR VALIDAR en sitio)
SIN_FRONTAL = {2, 4, 5, 6, 7, 8, 10, 11, 12, 13, 15, 16, 17, 18, 19, 20, 21, 22, 23}
comp, res = wb['Componentes'], wb['Resultados']
A = {v: {t: [0.0]*6 for t in range(1, 24)} for v in 'AB'}
pared = {}
for r in comp.iter_rows(min_row=2, values_only=True):
    if not isinstance(r[0], (int, float)): continue
    t, kind, zona, nombre, mat, net = int(r[0]), r[1], r[2], r[3], r[4], r[6]
    if kind == 'Superficie': pared[(t, zona)] = mat.lower()
for r in comp.iter_rows(min_row=2, values_only=True):
    if not isinstance(r[0], (int, float)): continue
    t, kind, zona, nombre, mat, net = int(r[0]), r[1], r[2], r[3], r[4], r[6]
    m = mat.lower()
    if kind == 'Mobiliario' and nombre == 'Silla':
        A['A'][t] = [A['A'][t][k] + net*SILLA_A[k] for k in F]; continue
    if kind == 'Mobiliario':
        A['A'][t] = [A['A'][t][k] + net*MATERIALES[m][1][k] for k in F]; continue  # mesa solo en A
    alpha = MATERIALES[m][1]
    if kind == 'Objeto adherido' and nombre.startswith('Ventana'):
        if (zona == 'Frontal' and t in SIN_FRONTAL) or t == 15:
            alpha = MATERIALES[pared[(t, zona)]][1]
        elif zona == 'Frontal' and t in ABIERTA:
            alpha = [1.0]*6
    for v in 'AB':
        A[v][t] = [A[v][t][k] + net*alpha[k] for k in F]
for t in range(1, 24):
    d = getattr(s, f'salonTipo{t}')['dimensiones']
    piso = d['largo']*d['ancho']
    A['B'][t] = [A['B'][t][k] + 0.05*piso for k in F]
def nivel(x):
    return next(n for lim, n in [(1.4,'Excelente'),(4.8,'Buena'),(11.4,'Regular'),(24.2,'Pobre'),(46.5,'Mala'),(1e9,'Crítico')] if x <= lim)
with open(out, 'w', encoding='utf-8') as f:
    f.write('tipo;V;variante;TR125;TR250;TR500;TR1000;TR2000;TR4000;TrMID_sabine;TrMID_eyring;limite_NTC;NTC;BB93;alfa2000;Dc;ALCons;nivel\n')
    for t in range(1, 24):
        row = [c.value for c in res[9+t]]; V, S = row[2], row[3]
        lim = 0.6 if V <= 283 else 0.7
        for v in 'AB':
            a = A[v][t]
            T = [0.161*V/a[k] for k in F]
            Te = [-0.161*V/(S*math.log(1-a[k]/S)) for k in F]
            tm, te = sum(T[2:5])/3, sum(Te[2:5])/3
            al = a[4]/S; R = S*al/(1-al); Dc = 0.14*math.sqrt(2*R)
            alc = 200*1.5**2*T[4]**2/(V*2) if 1.5 <= 3.16*Dc else 9*T[4]
            f.write(f'{t};{V:.2f};{v};' + ';'.join(f'{x:.2f}' for x in T) +
                    f';{tm:.2f};{te:.2f};{lim};{"Cumple" if max(tm,te)<=lim else "No cumple"};{"Cumple" if max(tm,te)<=0.8 else "No cumple"};{al:.3f};{Dc:.2f};{alc:.2f};{nivel(alc)}\n')
