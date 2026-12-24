"""Registro de la prueba de usabilidad de Room Acoustic (5 participantes, 3 tareas, SUS)."""
import sys, openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter as L
from openpyxl.worksheet.datavalidation import DataValidation

OUT = sys.argv[1]
A = "Arial"
fn = Font(name=A, size=10); fb = Font(name=A, size=10, bold=True); ft = Font(name=A, size=13, bold=True)
fi = Font(name=A, size=10, color="0000FF"); fe = Font(name=A, size=10, italic=True, color="808080")
head_fill = PatternFill("solid", fgColor="D9E1F2"); user = PatternFill("solid", fgColor="FFFF00")
thin = Side(style="thin", color="999999"); bd = Border(left=thin, right=thin, top=thin, bottom=thin)
ctr = Alignment(horizontal="center", vertical="center", wrap_text=True)
wrap = Alignment(wrap_text=True, vertical="top")


def header(ws, row, labels, widths):
    for j, t in enumerate(labels, 1):
        c = ws.cell(row=row, column=j, value=t); c.font = fb; c.fill = head_fill; c.alignment = ctr; c.border = bd
    for j, w in enumerate(widths, 1):
        ws.column_dimensions[L(j)].width = w


wb = openpyxl.Workbook()
ws = wb.active; ws.title = "Leeme"
txt = [
    ("Registro de la prueba de usabilidad — Room Acoustic", ft),
    ("Acompaña al protocolo de la prueba (documento «Protocolo de la prueba de usabilidad»). Cinco participantes sin formación en acústica realizan tres tareas y responden el cuestionario SUS.", fn),
    ("", fn),
    ("Qué llenar: solo las celdas amarillas de las hojas Participantes, Tareas y SUS. Las hojas Resumen y las columnas en negro se calculan solas.", fb),
    ("La fila «Ejemplo» (P0) muestra el formato esperado y no entra en los cálculos; se puede dejar o borrar.", fn),
    ("", fn),
    ("Puntaje SUS (Brooke, 1996): ítems impares aportan (respuesta − 1); ítems pares aportan (5 − respuesta); la suma se multiplica por 2,5 y da un valor de 0 a 100.", fn),
    ("Criterio de aceptación PROPUESTO (debe aprobarlo el equipo antes de aplicar la prueba): cada tarea completada sin ayuda por al menos 4 de 5 participantes (80 %) y puntaje SUS medio de al menos 68, valor que la literatura sobre el SUS suele tomar como promedio.", fn),
    ("Para el documento: la Tabla de 8.2.4.4 se llena con la hoja Resumen.", fn),
]
for i, (t, f) in enumerate(txt, 1):
    c = ws.cell(row=i, column=1, value=t); c.font = f; c.alignment = wrap
ws.column_dimensions["A"].width = 120

# Participantes
wp = wb.create_sheet("Participantes")
header(wp, 1, ["ID", "Perfil (estudiante, docente u otro)", "Formación en acústica", "Fecha", "Equipo y versión del software", "Observador"], [7, 26, 20, 12, 30, 18])
ex = ["P0 (Ejemplo)", "Estudiante de Ingeniería Industrial", "No", "2027-01-10", "Portátil Windows 11; versión de entrega", "Daniel"]
for j, v in enumerate(ex, 1):
    c = wp.cell(row=2, column=j, value=v); c.font = fe; c.border = bd
for i in range(1, 6):
    wp.cell(row=i + 2, column=1, value=f"P{i}").font = fb
    for j in range(2, 7):
        c = wp.cell(row=i + 2, column=j); c.fill = user; c.border = bd; c.font = fi
dv = DataValidation(type="list", formula1='"Sí,No"', allow_blank=True); wp.add_data_validation(dv); dv.add("C3:C7")

# Tareas
wt = wb.create_sheet("Tareas")
tareas = ["T1. Evaluar un aula nueva", "T2. Consultar un tipo de salón", "T3. Exportar el reporte PDF"]
cols = ["ID"]
for t in tareas:
    cols += [f"{t}: resultado", f"{t}: tiempo (s)", f"{t}: errores", f"{t}: observaciones"]
header(wt, 1, cols, [8] + [13, 10, 9, 30] * 3)
ex = ["P0 (Ejemplo)", "Sin ayuda", 185, 1, "Buscó el botón Iniciar análisis en la parte superior",
      "Sin ayuda", 60, 0, "", "Con ayuda", 95, 2, "No encontró dónde guardar el archivo"]
for j, v in enumerate(ex, 1):
    c = wt.cell(row=2, column=j, value=v); c.font = fe; c.border = bd
dvr = DataValidation(type="list", formula1='"Sin ayuda,Con ayuda,No completó"', allow_blank=True); wt.add_data_validation(dvr)
for i in range(1, 6):
    r = i + 2
    wt.cell(row=r, column=1, value=f"P{i}").font = fb
    for j in range(2, len(cols) + 1):
        c = wt.cell(row=r, column=j); c.fill = user; c.border = bd; c.font = fi
    for k in range(3):
        dvr.add(f"{L(2 + 4 * k)}{r}")

# SUS
wsus = wb.create_sheet("SUS")
items = [
    "1. Creo que me gustaría usar este software con frecuencia.",
    "2. Encontré el software innecesariamente complejo.",
    "3. Pensé que el software era fácil de usar.",
    "4. Creo que necesitaría el apoyo de una persona con conocimientos técnicos para poder usar este software.",
    "5. Encontré que las distintas funciones del software estaban bien integradas.",
    "6. Pensé que había demasiada inconsistencia en el software.",
    "7. Imagino que la mayoría de las personas aprendería a usar este software muy rápidamente.",
    "8. Encontré el software muy difícil de usar.",
    "9. Me sentí muy seguro(a) usando el software.",
    "10. Necesité aprender muchas cosas antes de poder empezar a usar el software.",
]
wsus["A1"] = "Respuestas de 1 (totalmente en desacuerdo) a 5 (totalmente de acuerdo). Traducción al español de los ítems de Brooke (1996) hecha por el equipo; POR VALIDAR si se adopta una versión en español publicada."
wsus["A1"].font = fb; wsus["A1"].alignment = wrap
wsus.merge_cells("A1:M1"); wsus.row_dimensions[1].height = 30
header(wsus, 3, ["ID"] + [f"Ítem {k}" for k in range(1, 11)] + ["Puntaje SUS", "Completo"], [12] + [7] * 10 + [12, 10])
dvs = DataValidation(type="whole", operator="between", formula1="1", formula2="5", allow_blank=True); wsus.add_data_validation(dvs)
rows = [("P0 (Ejemplo)", [4, 2, 4, 2, 4, 1, 5, 2, 4, 2])] + [(f"P{i}", None) for i in range(1, 6)]
for k, (pid, vals) in enumerate(rows):
    r = 4 + k
    c = wsus.cell(row=r, column=1, value=pid); c.font = fe if vals else fb; c.border = bd
    for j in range(10):
        c = wsus.cell(row=r, column=2 + j, value=(vals[j] if vals else None)); c.border = bd; c.alignment = ctr
        if vals: c.font = fe
        else: c.fill = user; c.font = fi; dvs.add(c.coordinate)
    odd = "+".join(f"({L(2 + j)}{r}-1)" for j in (0, 2, 4, 6, 8))
    even = "+".join(f"(5-{L(2 + j)}{r})" for j in (1, 3, 5, 7, 9))
    c = wsus.cell(row=r, column=12, value=f"=IF(COUNT(B{r}:K{r})=10,({odd}+{even})*2.5,\"\")"); c.font = fn; c.border = bd; c.number_format = "0.0"
    c = wsus.cell(row=r, column=13, value=f"=IF(COUNT(B{r}:K{r})=10,\"Sí\",\"No\")"); c.font = fn; c.border = bd; c.alignment = ctr
for k, t in enumerate(items):
    c = wsus.cell(row=11 + k, column=1, value=t); c.font = fn
wsus.cell(row=10, column=1, value="Ítems del cuestionario:").font = fb

# Resumen
wr = wb.create_sheet("Resumen")
header(wr, 1, ["Tarea", "Completaron sin ayuda", "Con ayuda", "No completaron", "Tasa sin ayuda", "Tiempo medio (s)", "Errores medios", "Cumple criterio (≥ 80 %)"], [32, 12, 11, 13, 11, 13, 11, 14])
for k, t in enumerate(tareas):
    r = 2 + k; c0 = 2 + 4 * k
    res = f"Tareas!{L(c0)}3:{L(c0)}7"; tim = f"Tareas!{L(c0 + 1)}3:{L(c0 + 1)}7"; err = f"Tareas!{L(c0 + 2)}3:{L(c0 + 2)}7"
    vals = [t, f'=COUNTIF({res},"Sin ayuda")', f'=COUNTIF({res},"Con ayuda")', f'=COUNTIF({res},"No completó")',
            f'=IF(COUNTA({res})=0,"",B{r}/COUNTA({res}))', f'=IF(COUNT({tim})=0,"",AVERAGE({tim}))',
            f'=IF(COUNT({err})=0,"",AVERAGE({err}))', f'=IF(E{r}="","",IF(E{r}>=Parametros_criterio,"Sí","No"))']
    for j, v in enumerate(vals, 1):
        c = wr.cell(row=r, column=j, value=v); c.font = fn; c.border = bd
        if j == 5: c.number_format = "0%"
        if j in (6, 7): c.number_format = "0.0"
        if j >= 2: c.alignment = ctr
wr["A7"] = "Puntaje SUS medio"; wr["B7"] = '=IF(COUNT(SUS!L5:L9)=0,"",AVERAGE(SUS!L5:L9))'
wr["A8"] = "Puntaje SUS mínimo"; wr["B8"] = '=IF(COUNT(SUS!L5:L9)=0,"",MIN(SUS!L5:L9))'
wr["A9"] = "Puntaje SUS máximo"; wr["B9"] = '=IF(COUNT(SUS!L5:L9)=0,"",MAX(SUS!L5:L9))'
wr["A10"] = "SUS cumple criterio (≥ 68)"; wr["B10"] = '=IF(B7="","",IF(B7>=B13,"Sí","No"))'
wr["A12"] = "Criterio de tasa sin ayuda (propuesto)"; wr["B12"] = 0.8
wr["A13"] = "Criterio SUS medio (propuesto)"; wr["B13"] = 68
for a in ("A7", "A8", "A9", "A10", "A12", "A13"): wr[a].font = fb
for b in ("B7", "B8", "B9"): wr[b].number_format = "0.0"; wr[b].font = fn
wr["B10"].font = fn
wr["B12"].number_format = "0%"; wr["B12"].font = fi; wr["B13"].font = fi
wr["C12"] = "Propuesta; aprobar antes de aplicar la prueba."; wr["C12"].font = fe
from openpyxl.workbook.defined_name import DefinedName
wb.defined_names["Parametros_criterio"] = DefinedName("Parametros_criterio", attr_text="Resumen!$B$12")
wb.save(OUT)
