"""Escenario «según fotos y anexo 3 del estudio de 2020» (verificación, no cambia el software).

Uso: python3 escenario_fotos_2020.py <repo> <texto_pdf_estudio> <salida_csv>
Parte de la hoja de referencia (Componentes) y aplica solo estos ajustes:
  1. Sillas: pupitre de concha plástica (fotos del Anexo 5) con el área por silla de un
     ensayo ISO 354 de silla rígida (SP 2017, informe 6P10120): 0,04 0,02 0,02 0,03 0,04 0,02 m².
  2. Ventana «frontal» de 6,2475 m²: el Anexo 3 del estudio no la registra en los tipos
     marcados AA/No; se reemplaza por pared (mismo material de la pared).
  3. Tipo 15: el Anexo 3 dice «0 ventanas»; también se quita la ventana trasera.
  4. Ventanas abiertas (Anexo 3: tipos 1, 3, 9 y 14): α = 1 (ventana abierta) en vez de vidrio.
"""
import sys, re, math, openpyxl, importlib, io, contextlib
repo, txt, out = sys.argv[1:4]
sys.path.insert(0, repo)
with contextlib.redirect_stdout(io.StringIO()):
    s = importlib.import_module('Datos.salones')
wb = openpyxl.load_workbook(f'{repo}/docs/05_Calidad_y_Validacion/verificacion/Hoja_referencia_23_tipos.xlsx', data_only=True)
coef = {r[0].value.lower(): [c.value for c in r[1:7]] for r in wb['Coeficientes'].iter_rows(min_row=2) if r[0].value}
comp, res = wb['Componentes'], wb['Resultados']
F = range(6)
SILLA = [0.04, 0.02, 0.02, 0.03, 0.04, 0.02]
ABIERTA = {1, 3, 9, 14}
SIN_VENTANA_FRONTAL = {2, 4, 5, 6, 7, 8, 10, 11, 12, 13, 15, 16, 17, 18, 19, 20, 21, 22, 23}
A = {t: [0.0]*6 for t in range(1, 24)}; nsillas = {}
for r in comp.iter_rows(min_row=2, values_only=True):
    if not isinstance(r[0], (int, float)): continue
    t = int(r[0])
    if r[1] == 'Mobiliario' and r[3] == 'Silla':
        nsillas[t] = r[5]; continue
    for k in F: A[t][k] += r[13+k] or 0
vid = coef['vidrio']
for t in range(1, 24):
    A[t] = [A[t][k] + nsillas[t]*SILLA[k] for k in F]
    d = getattr(s, f'salonTipo{t}')['materiales']
    for z, p in d.items():
        pared = coef[p['material'].lower()]
        for o in p.get('objetos_adheridos') or []:
            if not o['nombre'].startswith('Ventana'): continue
            a = o['area']
            quitar = (z == 'Frontal' and t in SIN_VENTANA_FRONTAL) or (t == 15)
            if quitar:
                A[t] = [A[t][k] - a*vid[k] + a*pared[k] for k in F]
            elif z == 'Frontal' and t in ABIERTA:
                A[t] = [A[t][k] - a*vid[k] + a*1.0 for k in F]
# TR del estudio (sección 9.1, Sabine)
lines = open(txt, encoding='utf-8').read().split('\n')
est = {}
for i, l in enumerate(lines[2770:3040]):
    m = re.match(r'^\s*(\d{1,2})\s+.*?((?:\d,\d\d\s+){5}\d,\d\d)\s*$', l)
    if m and int(m.group(1)) not in est:
        est[int(m.group(1))] = [float(x.replace(',', '.')) for x in m.group(2).split()]
with open(out, 'w', encoding='utf-8') as f:
    f.write('tipo;TrMID_sabine;TrMID_eyring;TR2000;alfa;Dc;ALCons;nivel;BB93;TrMID_estudio2020\n')
    for t in range(1, 24):
        row = [c.value for c in res[9+t]]; V, S = row[2], row[3]
        T = [0.161*V/A[t][k] for k in F]
        Te = [-0.161*V/(S*math.log(1-A[t][k]/S)) for k in F]
        tm, te = sum(T[2:5])/3, sum(Te[2:5])/3
        al = A[t][4]/S; R = S*al/(1-al); Dc = 0.14*math.sqrt(2*R)
        alc = 200*1.5**2*T[4]**2/(V*2) if 1.5 <= 3.16*Dc else 9*T[4]
        niv = next(n for lim, n in [(1.4,'Excelente'),(4.8,'Buena'),(11.4,'Regular'),(24.2,'Pobre'),(46.5,'Mala'),(1e9,'Crítico')] if alc <= lim)
        e = est.get(t); em = round(sum(e[2:5])/3, 2) if e else ''
        f.write(f'{t};{tm:.2f};{te:.2f};{T[4]:.2f};{al:.3f};{Dc:.2f};{alc:.2f};{niv};{"Cumple" if max(tm,te)<=0.8 else "Fuera"};{em}\n')
