"""Construye la hoja de referencia independiente para la verificación matemática
de los 23 tipos de salón (Room Acoustic). Los datos de entrada se copian de
Datos/salones.py y Datos/coefs_absorcion.xlsx; todos los cálculos son fórmulas
de Excel, independientes del código Python del software."""
import sys, copy, openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter as L
from openpyxl.comments import Comment

REPO = sys.argv[1]
OUT = sys.argv[2]
sys.path.insert(0, REPO)
import Datos.salones as s

F = [125, 250, 500, 1000, 2000, 4000]
ARIAL = "Arial"
f_norm = Font(name=ARIAL, size=10)
f_bold = Font(name=ARIAL, size=10, bold=True)
f_title = Font(name=ARIAL, size=13, bold=True)
f_input = Font(name=ARIAL, size=10, color="0000FF")
f_link = Font(name=ARIAL, size=10, color="008000")
fill_head = PatternFill("solid", fgColor="D9E1F2")
fill_user = PatternFill("solid", fgColor="FFFF00")
thin = Side(style="thin", color="999999")
border = Border(left=thin, right=thin, top=thin, bottom=thin)
wrap = Alignment(wrap_text=True, vertical="top")
center = Alignment(horizontal="center", vertical="center", wrap_text=True)


def head(ws, row, labels, widths=None):
    for j, t in enumerate(labels, 1):
        c = ws.cell(row=row, column=j, value=t)
        c.font = f_bold; c.fill = fill_head; c.alignment = center; c.border = border
    if widths:
        for j, w in enumerate(widths, 1):
            ws.column_dimensions[L(j)].width = w
    ws.freeze_panes = ws.cell(row=row + 1, column=1)


wb = openpyxl.Workbook()

# ---------------------------------------------------------------- Léeme
ws = wb.active; ws.title = "Leeme"
lines = [
    ("Hoja de referencia para la verificación matemática — Room Acoustic", f_title),
    ("Propósito: calcular de forma independiente del código Python el tiempo de reverberación (Sabine y Eyring), el Tr MID, la comparación con la NTC 4595:2025 y la BB93, y el %ALCons de los 23 tipos de salón del Bloque H, para compararlos con los resultados del software (plan de pruebas, Tabla 5 del documento).", f_norm),
    ("", f_norm),
    ("Modelo implementado (el del documento, con las correcciones aprobadas):", f_bold),
    ("• Área de cada superficie = área bruta − área de sus objetos adheridos. A por banda = Σ S·α + Σ (objetos adheridos) S·α + Σ (mobiliario) n·a, con a = absorción por unidad (m²) de la tabla de coeficientes.", f_norm),
    ("• Sabine: TR = 0,161·V/A.   Eyring: TR = −0,161·V / (S·ln(1 − A/S)).   Tr MID = promedio de 500, 1000 y 2000 Hz.", f_norm),
    ("• Criterios: NTC 4595:2025 → 0,6 s si V ≤ 283 m³; 0,7 s si V ≤ 566 m³; sin requisito por encima. BB93 → 0,8 s. Dentro del criterio solo si el Tr MID de Sabine y el de Eyring no superan el límite.", f_norm),
    ("• Inteligibilidad (corrección aprobada, aún no implementada en el software): ᾱ = A(2000)/S;  R = S·ᾱ/(1 − ᾱ);  Dc = 0,14·√(Q·R) con Q = 2;  %ALCons = 200·r²·T²/(V·Q) si r ≤ 3,16·Dc, o 9·T si r > 3,16·Dc, con T = TR de Sabine en 2000 Hz y r = 1,5 m.", f_norm),
    ("• Nivel de inteligibilidad: ≤ 1,4 Excelente; ≤ 4,8 Buena; ≤ 11,4 Regular; ≤ 24,2 Pobre; ≤ 46,5 Mala; > 46,5 Crítico.", f_norm),
    ("", f_norm),
    ("Hojas:", f_bold),
    ("• Coeficientes: tabla de 39 materiales copiada de Datos/coefs_absorcion.xlsx (fuente secundaria; ver pendiente en 8.2.1.4).", f_norm),
    ("• Datos_tipos: dimensiones de los 23 tipos, copiadas de Datos/salones.py.", f_norm),
    ("• Componentes: una fila por superficie, objeto adherido o mueble, con su coeficiente buscado por nombre y su absorción por banda.", f_norm),
    ("• Resultados: cálculos por tipo de salón.", f_norm),
    ("• Comparacion: pegar aquí los resultados del software (celdas amarillas) para obtener la diferencia y si cumple la tolerancia (0,01 s en TR; 0,1 puntos en %ALCons).", f_norm),
    ("", f_norm),
    ("Convenciones: texto azul = dato de entrada copiado de la fuente; negro = fórmula; verde = referencia a otra hoja; relleno amarillo = celda que debe llenar el usuario.", f_norm),
    ("", f_norm),
    ("Decisiones y advertencias:", f_bold),
    ("• La búsqueda de materiales no distingue mayúsculas: «Hormigón Normal» (tipos 8, 9, 14, 15 y 16) encuentra «Hormigón normal», como hará el software después de la corrección.", f_norm),
    ("• Tipo 17 (decisión del 2026-12-24): Datos/salones.py registra «Escritorios de madera y metal», material que no existe en la tabla y que no proviene del estudio de 2020 (este solo indica 20 sillas para el aula 411, sin material). Aquí se usa «Butaca bien tapizada», igual que en los otros 22 tipos. El tipo de silla real de todo el Bloque H sigue POR VALIDAR.", f_norm),
    ("• Tipo 18: el software guarda su aula con la clave «aula» (501) en lugar de «aulas»; aquí se registra 501. Confirmar en el estudio de 2020.", f_norm),
    ("• Esta hoja usa los valores sin redondear; el software redondea el TR por banda a dos decimales. Las diferencias por redondeo quedan dentro de la tolerancia.", f_norm),
]
for i, (t, fnt) in enumerate(lines, 1):
    c = ws.cell(row=i, column=1, value=t); c.font = fnt; c.alignment = Alignment(wrap_text=True, vertical="top")
ws.column_dimensions["A"].width = 130

# ---------------------------------------------------------------- Coeficientes
wc = wb.create_sheet("Coeficientes")
head(wc, 1, ["Material"] + [f"{f} Hz" for f in F], [42] + [10] * 6)
src = openpyxl.load_workbook(f"{REPO}/Datos/coefs_absorcion.xlsx", data_only=True).active
mats = [r for r in list(src.iter_rows(values_only=True))[1:] if r[0]]
for i, r in enumerate(mats, 2):
    for j, v in enumerate(r[:7], 1):
        c = wc.cell(row=i, column=j, value=v); c.font = f_input; c.border = border
        if j > 1: c.number_format = "0.00"
NCOEF = 1 + len(mats)
wc.cell(row=NCOEF + 2, column=1, value="Fuente: Datos/coefs_absorcion.xlsx del repositorio (copia literal). Para mobiliario, el valor es la absorción por unidad en m².").font = Font(name=ARIAL, size=9, italic=True)
COEF_RANGE = f"Coeficientes!$A$2:$A${NCOEF}"

# ---------------------------------------------------------------- Datos_tipos
wd = wb.create_sheet("Datos_tipos")
head(wd, 1, ["Tipo", "Aulas", "Largo (m)", "Ancho (m)", "Altura (m)"], [8, 22, 11, 11, 11])
tipos = []
for i in range(1, 24):
    t = copy.deepcopy(getattr(s, f"salonTipo{i}"))
    tipos.append(t)
    d = t["dimensiones"]
    aulas = t.get("aulas") or t.get("aula")
    vals = [i, str(aulas).replace("-", "–"), d["largo"], d["ancho"], d["altura"]]
    for j, v in enumerate(vals, 1):
        c = wd.cell(row=i + 1, column=j, value=v); c.font = f_input; c.border = border
        if j >= 3: c.number_format = "0.00"
wd.cell(row=19, column=2).comment = Comment("En Datos/salones.py el tipo 18 usa la clave 'aula' (no 'aulas'). Confirmar en el estudio de 2020.", "Room Acoustic")
wd.cell(row=26, column=1, value="Fuente: Datos/salones.py (salonTipo1 a salonTipo23).").font = Font(name=ARIAL, size=9, italic=True)

# ---------------------------------------------------------------- Componentes
wk = wb.create_sheet("Componentes")
hdr = ["Tipo", "Componente", "Zona", "Nombre", "Material", "Área bruta (m²) o cantidad", "Área neta (m²) o cantidad"] + \
      [f"α {f}" for f in F] + [f"A {f} (m²)" for f in F] + ["Sin coeficiente"]
head(wk, 1, hdr, [7, 16, 11, 16, 40, 13, 13] + [8] * 6 + [10] * 6 + [11])
gross = {"Frontal": "ancho*altura", "Trasera": "ancho*altura", "Izquierda": "largo*altura",
         "Derecha": "largo*altura", "Piso": "largo*ancho", "Techo": "largo*ancho"}
row = 2
for i, t in enumerate(tipos, 1):
    for zona, p in t["materiales"].items():
        drow = i + 1
        dims = {"largo": f"Datos_tipos!$C${drow}", "ancho": f"Datos_tipos!$D${drow}", "altura": f"Datos_tipos!$E${drow}"}
        a, b = gross[zona].split("*")
        area_f = f"={dims[a]}*{dims[b]}"
        entries = [("Superficie", zona, zona, p["material"], area_f)]
        for o in p.get("objetos_adheridos", []):
            entries.append(("Objeto adherido", zona, o.get("nombre", ""), o["material"], o["area"]))
        for comp, z, nom, mat, q in entries:
            vals = [i, comp, z, nom, mat, q]
            for j, v in enumerate(vals, 1):
                c = wk.cell(row=row, column=j, value=v); c.border = border
                c.font = f_norm if (j == 6 and isinstance(v, str)) or j == 2 else f_input
            wk.cell(row=row, column=6).number_format = "0.00"
            row += 1
    for o in t.get("objetos_adicionales") or []:
        mat = o["material"]
        if i == 17 and mat == "Escritorios de madera y metal":
            # Decisión 2026-12-24: el estudio de 2020 solo da 20 sillas para el aula 411, sin
            # material; se usa el mismo de los otros 22 tipos (Butaca bien tapizada).
            mat = "Butaca bien tapizada"
        vals = [i, "Mobiliario", "—", o.get("nombre", ""), mat, o["cantidad"]]
        for j, v in enumerate(vals, 1):
            c = wk.cell(row=row, column=j, value=v); c.border = border; c.font = f_norm if j == 2 else f_input
        wk.cell(row=row, column=6).number_format = "0"
        row += 1
NK = row - 1
for r in range(2, NK + 1):
    c = wk.cell(row=r, column=7, value=f"=IF($B{r}=\"Superficie\",$F{r}-SUMIFS($F$2:$F${NK},$A$2:$A${NK},$A{r},$C$2:$C${NK},$C{r},$B$2:$B${NK},\"Objeto adherido\"),$F{r})")
    c.font = f_norm; c.number_format = "0.00"; c.border = border
    for k in range(6):
        col_a = 8 + k; col_A = 14 + k
        c = wk.cell(row=r, column=col_a,
                    value=f"=IFERROR(INDEX(Coeficientes!{L(2+k)}$2:{L(2+k)}${NCOEF},MATCH($E{r},{COEF_RANGE},0)),\"\")")
        c.font = f_link; c.number_format = "0.00"; c.border = border
        c = wk.cell(row=r, column=col_A, value=f"=IF({L(col_a)}{r}=\"\",0,$G{r}*{L(col_a)}{r})")
        c.font = f_norm; c.number_format = "0.000"; c.border = border
    c = wk.cell(row=r, column=20, value=f"=IF(ISNA(MATCH($E{r},{COEF_RANGE},0)),\"Sí\",\"No\")")
    c.font = f_norm; c.border = border; c.alignment = center

# ---------------------------------------------------------------- Resultados
wr = wb.create_sheet("Resultados")
pars = [("r (m)", 1.5, "Distancia de referencia entre hablante y oyente (documento, 8.3)."),
        ("Q", 2, "Factor de directividad de la voz humana (documento, 6.1.5)."),
        ("Límite BB93 (s)", 0.8, "BB93 (2015), Tabla 6: aula, Tmf ≤ 0,8 s."),
        ("NTC hasta 283 m³ (s)", 0.6, "NTC 4595:2025, Tabla 21: V ≤ 283 m³."),
        ("NTC hasta 566 m³ (s)", 0.7, "NTC 4595:2025, Tabla 21: 283 < V ≤ 566 m³.")]
wr["A1"] = "Parámetros"; wr["A1"].font = f_bold
for k, (n, v, note) in enumerate(pars, 2):
    wr.cell(row=k, column=1, value=n).font = f_norm
    c = wr.cell(row=k, column=2, value=v); c.font = f_input; c.border = border
    wr.cell(row=k, column=3, value=note).font = Font(name=ARIAL, size=9, italic=True)
R0 = 9
cols = (["Tipo", "Aulas", "V (m³)", "S (m²)"] + [f"A {f}" for f in F] +
        [f"Sabine {f}" for f in F] + [f"Eyring {f}" for f in F] +
        ["Tr MID Sabine (s)", "Tr MID Eyring (s)", "Límite NTC (s)", "NTC 4595:2025", "BB93",
         "ᾱ (2000 Hz)", "R (m²)", "Dc (m)", "3,16·Dc (m)", "%ALCons (r = 1,5 m)", "Nivel", "Material sin coeficiente"])
head(wr, R0, cols, [7, 18, 9, 9] + [8] * 6 + [9] * 12 + [11, 11, 10, 13, 11, 10, 9, 8, 10, 12, 12, 13])
wr.freeze_panes = wr.cell(row=R0 + 1, column=3)
for i in range(1, 24):
    r = R0 + i; d = i + 1
    C = lambda n: L(n)
    vals = {
        1: f"=Datos_tipos!A{d}", 2: f"=Datos_tipos!B{d}",
        3: f"=Datos_tipos!C{d}*Datos_tipos!D{d}*Datos_tipos!E{d}",
        4: f"=2*(Datos_tipos!C{d}*Datos_tipos!D{d}+Datos_tipos!C{d}*Datos_tipos!E{d}+Datos_tipos!D{d}*Datos_tipos!E{d})",
    }
    for k in range(6):
        vals[5 + k] = f"=SUMIFS(Componentes!{L(14+k)}:{L(14+k)},Componentes!$A:$A,$A{r})"
    flag = f"$AH{r}=\"Sí\""
    for k in range(6):
        vals[11 + k] = f"=IF({flag},\"\",0.161*$C{r}/{L(5+k)}{r})"
        vals[17 + k] = f"=IF({flag},\"\",-0.161*$C{r}/($D{r}*LN(1-{L(5+k)}{r}/$D{r})))"
    vals[23] = f"=IF({flag},\"\",AVERAGE(M{r}:O{r}))"
    vals[24] = f"=IF({flag},\"\",AVERAGE(S{r}:U{r}))"
    vals[25] = f"=IF($C{r}<=283,$B$5,IF($C{r}<=566,$B$6,\"\"))"
    vals[26] = f"=IF({flag},\"\",IF(Y{r}=\"\",\"Sin requisito\",IF(AND(W{r}<=Y{r},X{r}<=Y{r}),\"Dentro\",\"Fuera\")))"
    vals[27] = f"=IF({flag},\"\",IF(AND(W{r}<=$B$4,X{r}<=$B$4),\"Dentro\",\"Fuera\"))"
    vals[28] = f"=IF({flag},\"\",I{r}/$D{r})"
    vals[29] = f"=IF({flag},\"\",$D{r}*AB{r}/(1-AB{r}))"
    vals[30] = f"=IF({flag},\"\",0.14*SQRT($B$3*AC{r}))"
    vals[31] = f"=IF({flag},\"\",3.16*AD{r})"
    vals[32] = f"=IF({flag},\"\",IF($B$2<=AE{r},200*$B$2^2*O{r}^2/($C{r}*$B$3),9*O{r}))"
    vals[33] = (f"=IF({flag},\"\",IF(AF{r}<=1.4,\"Excelente\",IF(AF{r}<=4.8,\"Buena\",IF(AF{r}<=11.4,\"Regular\","
                f"IF(AF{r}<=24.2,\"Pobre\",IF(AF{r}<=46.5,\"Mala\",\"Crítico\"))))))")
    vals[34] = f"=IF(COUNTIFS(Componentes!$A:$A,$A{r},Componentes!$T:$T,\"Sí\")>0,\"Sí\",\"No\")"
    fmts = {3: "0.0", 4: "0.0"}
    for k in range(6): fmts[5 + k] = "0.00"
    for k in range(11, 25): fmts[k] = "0.00"
    fmts.update({25: "0.0", 28: "0.000", 29: "0.00", 30: "0.00", 31: "0.00", 32: "0.00"})
    for j, v in vals.items():
        c = wr.cell(row=r, column=j, value=v); c.border = border
        c.font = f_link if j <= 2 else f_norm
        if j in fmts: c.number_format = fmts[j]
        if j in (26, 27, 33, 34): c.alignment = center
wr.cell(row=R0 + 25, column=1, value="Ningún resultado de esta hoja es todavía resultado del software. Una celda en blanco indica que falta el coeficiente de algún material (columna «Material sin coeficiente»).").font = Font(name=ARIAL, size=9, italic=True)

# ---------------------------------------------------------------- Comparacion
wp = wb.create_sheet("Comparacion")
wp["A1"] = "Pegar en las celdas amarillas los valores que muestra el software para cada tipo (después de aplicar las correcciones). Tolerancias: 0,01 s en TR y 0,1 puntos en %ALCons (Tabla 5)."
wp["A1"].font = f_bold
wp["A2"] = "Tolerancia TR (s)"; wp["B2"] = 0.01
wp["A3"] = "Tolerancia %ALCons"; wp["B3"] = 0.1
for a in ("A2", "A3"): wp[a].font = f_norm
for b in ("B2", "B3"): wp[b].font = f_input
P0 = 5
pc = ["Tipo",
      "Sabine 2000 · hoja", "Sabine 2000 · software", "Dif.",
      "Eyring 2000 · hoja", "Eyring 2000 · software", "Dif.",
      "Tr MID Sabine · hoja", "Tr MID Sabine · software", "Dif.",
      "Tr MID Eyring · hoja", "Tr MID Eyring · software", "Dif.",
      "%ALCons · hoja", "%ALCons · software", "Dif.", "Cumple la tolerancia"]
head(wp, P0, pc, [7] + [11] * 15 + [14])
wp.freeze_panes = wp.cell(row=P0 + 1, column=2)
pairs = [("O", 2), ("U", 5), ("W", 8), ("X", 11), ("AF", 14)]
for i in range(1, 24):
    r = P0 + i; rr = R0 + i
    c = wp.cell(row=r, column=1, value=f"=Resultados!A{rr}"); c.font = f_link; c.border = border
    diffs = []
    for src_col, j in pairs:
        c = wp.cell(row=r, column=j, value=f"=Resultados!{src_col}{rr}"); c.font = f_link; c.border = border; c.number_format = "0.00"
        c = wp.cell(row=r, column=j + 1); c.fill = fill_user; c.border = border; c.number_format = "0.00"
        c = wp.cell(row=r, column=j + 2,
                    value=f"=IF(OR({L(j)}{r}=\"\",{L(j+1)}{r}=\"\"),\"\",{L(j+1)}{r}-{L(j)}{r})")
        c.font = f_norm; c.border = border; c.number_format = "0.00"
        diffs.append(L(j + 2))
    tr_ok = ",".join(f"ABS({d}{r})<=$B$2" for d in diffs[:4])
    c = wp.cell(row=r, column=17,
                value=(f"=IF(COUNTBLANK({diffs[0]}{r}:{diffs[4]}{r})>0,\"\","
                       f"IF(AND({tr_ok},ABS({diffs[4]}{r})<=$B$3),\"Sí\",\"No\"))"))
    c.font = f_norm; c.border = border; c.alignment = center
wp.cell(row=P0 + 25, column=1, value="Ejemplo de llenado: si el software muestra TR de Sabine en 2000 Hz = 1,43 s para el tipo 1, escribir 1.43 en la celda amarilla correspondiente.").font = Font(name=ARIAL, size=9, italic=True)

for sh in wb.worksheets:
    sh.sheet_view.zoomScale = 90
wb.save(OUT)
print("rows componentes", NK - 1)
