"""Modelo de materiales propuesto con fuentes citadas (verificación; no cambia el software).

Uso: python3 modelo_materiales_propuesto.py <repo> <salida_csv>
Toma la geometría y las áreas netas de la hoja de referencia (Componentes) y usa los
coeficientes de Base_materiales_propuesta.xlsx (hoja Propuesta). Variantes de mobiliario:
P principal (pupitre, mediana de fuentes), I inferior (silla ensayada ISO 354) y
S superior (mobiliario = 5 % del piso, guía ASA) y M media ocupación (NTC 4595:2025,
8.4.8: la mitad de los puestos con «Persona sentada»). Ver VALIDACION_COEFICIENTES.md, sección 8.
"""
import sys, math, openpyxl, importlib, io, contextlib
repo, out = sys.argv[1:3]
sys.path.insert(0, repo)
with contextlib.redirect_stdout(io.StringIO()):
    s = importlib.import_module('Datos.salones')
wb = openpyxl.load_workbook(f'{repo}/docs/05_Calidad_y_Validacion/verificacion/Hoja_referencia_23_tipos.xlsx', data_only=True)
F = range(6)
# Coeficientes: hoja «Propuesta» de Base_materiales_propuesta.xlsx (v3, fuentes citadas).
bp = openpyxl.load_workbook(f'{repo}/docs/02_Modelo_Acustico_y_Datos/Base_materiales_propuesta.xlsx', data_only=True)['Propuesta']
BASE = {r[0]: [round(x, 4) for x in r[4:10]] for r in bp.iter_rows(min_row=2, values_only=True) if r[0]}
# Asignación: material registrado hoy en salones.py -> material real (fotos) en la base v3
ASIGNA = {
    'revoque de cal y arena': 'Revoque liso pintado',
    'revoque rugoso': 'Revoque rugoso pintado',
    'hormigón rasado o monolítico': 'Baldosa cerámica',
    'hormigón rústico': 'Hormigón rústico',
    'hormigón normal': 'Hormigón sin pintar',
    'cielorraso de placas de yeso 13 mm + espacio aire': 'Cielorraso de placas de yeso 13 mm + espacio aire',
    'vidrio': 'Vidrio',
    'parquet de madera sobre contrapiso': 'Superficie dura (tablero)',
    'madera compensada sin cámara': 'Madera compensada sin cámara',
}
MATERIALES = {k: (v, BASE[v], '') for k, v in ASIGNA.items()}
PUPITRE = BASE['Pupitre de concha plástica']
PERSONA = BASE['Persona sentada (estudiante) con su silla']   # persona + su silla, por puesto
SILLA = {'P': PUPITRE, 'I': [0.04, 0.02, 0.02, 0.03, 0.04, 0.02], 'M': PUPITRE}
ABIERTA = {1, 3, 9, 14}                           # según Anexo 3 del estudio 2020 (decisión del equipo)
SIN_FRONTAL = {2, 4, 5, 6, 7, 8, 10, 11, 12, 13, 15, 16, 17, 18, 19, 20, 21, 22, 23}
# P principal vacío; I inferior; S superior (ASA 5 % del piso); M media ocupación (NTC 4595:2025, 8.4.8)
VARS = 'PISM'
comp, res = wb['Componentes'], wb['Resultados']
A = {v: {t: [0.0]*6 for t in range(1, 24)} for v in VARS}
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
        for v in 'PIM': A[v][t] = [A[v][t][k] + net*SILLA[v][k] for k in F]
        ocup = math.floor(net/2)   # media ocupación: la mitad de los puestos (por defecto)
        A['M'][t] = [A['M'][t][k] + ocup*(PERSONA[k] - PUPITRE[k]) for k in F]
        continue
    if kind == 'Mobiliario':
        for v in 'PIM': A[v][t] = [A[v][t][k] + net*MATERIALES[m][1][k] for k in F]  # mesa; en S va dentro del 5 %
        continue
    alpha = MATERIALES[m][1]
    if kind == 'Objeto adherido' and nombre.startswith('Ventana'):
        if (zona == 'Frontal' and t in SIN_FRONTAL) or t == 15:
            alpha = MATERIALES[pared[(t, zona)]][1]
        elif zona == 'Frontal' and t in ABIERTA:
            alpha = [1.0]*6
    for v in VARS:
        A[v][t] = [A[v][t][k] + net*alpha[k] for k in F]
for t in range(1, 24):
    d = getattr(s, f'salonTipo{t}')['dimensiones']
    piso = d['largo']*d['ancho']
    A['S'][t] = [A['S'][t][k] + 0.05*piso for k in F]
def nivel(x):
    return next(n for lim, n in [(1.4,'Excelente'),(4.8,'Buena'),(11.4,'Regular'),(24.2,'Pobre'),(46.5,'Mala'),(1e9,'Crítico')] if x <= lim)
with open(out, 'w', encoding='utf-8') as f:
    f.write('tipo;V;variante;TR125;TR250;TR500;TR1000;TR2000;TR4000;TrMID_sabine;TrMID_eyring;limite_NTC;NTC;BB93;alfa2000;Dc;ALCons;nivel\n')
    for t in range(1, 24):
        row = [c.value for c in res[9+t]]; V, S = row[2], row[3]
        lim = 0.6 if V <= 283 else 0.7
        for v in VARS:
            a = A[v][t]
            T = [0.161*V/a[k] for k in F]
            Te = [-0.161*V/(S*math.log(1-a[k]/S)) for k in F]
            tm, te = sum(T[2:5])/3, sum(Te[2:5])/3
            al = a[4]/S; R = S*al/(1-al); Dc = 0.14*math.sqrt(2*R)
            alc = 200*1.5**2*T[4]**2/(V*2) if 1.5 <= 3.16*Dc else 9*T[4]
            f.write(f'{t};{V:.2f};{v};' + ';'.join(f'{x:.2f}' for x in T) +
                    f';{tm:.2f};{te:.2f};{lim};{"Cumple" if max(tm,te)<=lim else "No cumple"};{"Cumple" if max(tm,te)<=0.8 else "No cumple"};{al:.3f};{Dc:.2f};{alc:.2f};{nivel(alc)}\n')
