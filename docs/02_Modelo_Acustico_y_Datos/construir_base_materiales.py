"""Construye Base_materiales_propuesta.xlsx (fuentes, valores por fuente y propuesta por mediana).

Uso: python3 construir_base_materiales.py <salida.xlsx>
La propuesta de cada banda es la MEDIANA de las fuentes marcadas «Sí» en la columna
«Entra en la mediana» (fórmula de Excel, trazable). Ver VALIDACION_COEFICIENTES.md, sección 7.
"""
import sys
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
out = sys.argv[1]
AR = Font(name='Arial', size=10); B = Font(name='Arial', size=10, bold=True)
H = PatternFill('solid', fgColor='1F3864'); HF = Font(name='Arial', size=10, bold=True, color='FFFFFF')
Y = PatternFill('solid', fgColor='FFF2CC'); thin = Side(style='thin', color='BFBFBF')
BD = Border(left=thin, right=thin, top=thin, bottom=thin)
FUENTES = [
 ('V08', 'VORLÄNDER, Michael. Auralization: Fundamentals of Acoustics, Modelling, Simulation, Algorithms and Acoustic Virtual Reality. Berlín: Springer, 2008. Anexo (tablas de absorción). Valores transcritos en la base de pyroomacoustics v0.11.1 (data/materials.json).', 'Libro de texto (anexo de datos)', 'https://pyroomacoustics.readthedocs.io/en/latest/pyroomacoustics.materials.database.html'),
 ('C98', 'CARRIÓN ISBERT, Antoni. Diseño acústico de espacios arquitectónicos. Barcelona: Edicions UPC, 1998. Tabla 2.1 (p. 73) y apartado 2.2.3.', 'Libro de texto universitario', 'https://core.ac.uk/download/41821071.pdf'),
 ('DK', 'DATAKUSTIK / akustik.ua. Absorption coefficients (tabla de datos por material, bandas de 125 a 4000 Hz).', 'Compilación técnica de fabricante de software', 'https://eclass.uth.gr/modules/document/file.php/ARCH_U_109/ENG_datakoustik_web_absorption_data_eng.pdf'),
 ('SEN', 'SENGPIEL, Eberhard. Absorption coefficients for the RT60 calculator (tabla clásica de coeficientes).', 'Compilación técnica', 'https://sengpielaudio.com/calculator-RT60Coeff.htm'),
 ('OLS', 'OLSON, H. F. Music, Physics and Engineering. Nueva York: Dover, 1967, p. 271 (tabla reproducida por Simon Fraser University, Handbook for Acoustic Ecology).', 'Libro (tabla reproducida)', 'https://www.sfu.ca/sonic-studio-webdav/cmns/Handbook/Absorption_Coefficient.html'),
 ('SP17', 'SP TECHNICAL RESEARCH INSTITUTE OF SWEDEN. Informe 6P10120, 2017-01-20: área de absorción equivalente por silla, ensayo ISO 354.', 'Ensayo de laboratorio acreditado', 'https://www.skandiform.se/media/3331/decibel_report.pdf'),
 ('ASA', 'ACOUSTICAL SOCIETY OF AMERICA. Classroom Acoustics for Architects, Anexo E: el mobiliario equivale a cerca del 5 % del área de piso.', 'Guía técnica', 'https://acousticalsociety.org/wp-content/uploads/2022/01/Classroom_Acoustics_for_Architects_4_18_15.pdf'),
 ('FADU', 'Tabla actual del software (Datos/coefs_absorcion.xlsx), derivada de la compilación «Tablas de Absorción» del curso de Acondicionamiento Acústico, FADU, Universidad de la República (Uruguay). Sin fuente primaria declarada.', 'Compilación académica secundaria', ''),
 ('MAN', 'Definición: una abertura (ventana abierta) absorbe toda la energía incidente, α = 1 (1 sabin por m²). Carrión 1998, apartado 2.2.3; Everest, The Master Handbook of Acoustics.', 'Definición física', 'https://www.globalspec.com/reference/68978/203279/evaluation-of-sound-absorption'),
]
# (material propuesto, nombre en el software, descripción real, unidad, [(fuente, nombre original, valores, entra_mediana, nota)])
MAT = [
 ('Revoque liso pintado', 'Revoque de cal y arena', 'Revoque de mortero liso, pintado de blanco, sobre mampostería (paredes de los pisos 2 a 5)', 'α por m²', [
   ('C98', 'Ladrillo revestido con yeso', [0.02,0.02,0.02,0.03,0.04,0.04], 'Sí', ''),
   ('DK', 'Painted plaster surface on masonry wall', [0.02,0.02,0.02,0.02,0.02,0.02], 'Sí', ''),
   ('DK', 'Lime cement plaster on masonry wall', [0.02,0.02,0.03,0.04,0.05,0.05], 'Sí', ''),
   ('SEN', 'Plaster: smooth on tile/brick', [0.013,0.015,0.02,0.03,0.04,0.05], 'Sí', ''),
   ('V08', 'Walls, rendered brickwork', [0.01,0.02,0.02,0.03,0.03,0.04], 'Sí', ''),
   ('DK', 'Plaster on solid wall', [0.04,0.05,0.06,0.08,0.04,0.06], 'Sí', 'Coincide con el valor actual del software (FADU)'),
   ('FADU', 'Revoque de cal y arena', [0.04,0.05,0.06,0.08,0.04,0.06], 'No', 'Duplicado de DK «Plaster on solid wall»; no se cuenta dos veces')]),
 ('Revoque rugoso pintado', 'Revoque rugoso', 'Revoque con textura rugosa, pintado (paredes del primer piso)', 'α por m²', [
   ('V08', 'Brick wall, stuccoed with a rough finish', [0.03,0.03,0.03,0.04,0.05,0.07], 'Sí', ''),
   ('V08', 'Rough lime wash', [0.02,0.03,0.04,0.05,0.04,0.03], 'Sí', ''),
   ('DK', 'Plaster, lime or gypsum on solid backing', [0.03,0.03,0.02,0.03,0.04,0.05], 'Sí', ''),
   ('FADU', 'Revoque rugoso', [0.03,0.03,0.06,0.08,0.04,0.06], 'Sí', '')]),
 ('Baldosa cerámica', 'Hormigón rasado o monolítico', 'Baldosa cerámica (gres rojo) con juntas de cemento (pisos de todas las aulas)', 'α por m²', [
   ('V08', 'Ceramic tiles with a smooth surface', [0.01,0.01,0.01,0.02,0.02,0.02], 'Sí', ''),
   ('DK', 'Ceramic tiles with smooth surface', [0.01,0.01,0.01,0.02,0.02,0.02], 'Sí', 'Puede compartir origen con V08'),
   ('V08', 'Marble floor', [0.01,0.01,0.01,0.02,0.02,0.02], 'Sí', 'Superficie dura equivalente'),
   ('C98', 'Hormigón macizo', [0.02,0.02,0.02,0.03,0.04,0.04], 'No', 'Material distinto (valor actual del software); solo referencia')]),
 ('Losa de concreto a la vista (rugosa)', 'Hormigón rústico', 'Losa de concreto sin acabado, con marcas de formaleta', 'α por m²', [
   ('V08', 'Rough concrete', [0.02,0.03,0.03,0.03,0.04,0.07], 'Sí', ''),
   ('DK', 'Rough concrete', [0.02,0.03,0.03,0.03,0.04,0.07], 'Sí', 'Puede compartir origen con V08'),
   ('C98', 'Hormigón macizo', [0.02,0.02,0.02,0.03,0.04,0.04], 'Sí', '')]),
 ('Losa de concreto liso sin pintar', 'Hormigón Normal', 'Losa de concreto liso, sin pintura', 'α por m²', [
   ('V08', 'Smooth unpainted concrete', [0.01,0.01,0.02,0.02,0.02,0.05], 'Sí', ''),
   ('DK', 'Smooth unpainted concrete', [0.01,0.01,0.02,0.02,0.02,0.05], 'Sí', 'Puede compartir origen con V08'),
   ('OLS', 'Concrete, unpainted', [0.010,0.012,0.016,0.019,0.023,0.035], 'Sí', ''),
   ('FADU', 'Hormigón normal', [0.01,0.01,0.02,0.02,0.02,0.04], 'Sí', '')]),
 ('Cielorraso de placas de yeso con cámara de aire', 'Cielorraso de placas de yeso 13 mm + espacio aire', 'Cielorraso suspendido de placas de yeso, cámara de aire sin material absorbente', 'α por m²', [
   ('V08', 'Plasterboard ceiling on battens with large air-space above', [0.20,0.15,0.10,0.08,0.04,0.02], 'Sí', ''),
   ('DK', 'Plasterboard on frame, 100mm airspace', [0.30,0.12,0.08,0.06,0.06,0.05], 'Sí', ''),
   ('FADU', 'Cielorraso de placas de yeso 13 mm + espacio aire', [0.12,0.10,0.05,0.05,0.05,0.05], 'Sí', '')]),
 ('Vidrio de ventana', 'Vidrio', 'Vidrio sencillo en marco de aluminio (ventanas y panel de las puertas)', 'α por m²', [
   ('V08', 'Glass window, 0.68 kg/m2', [0.10,0.05,0.04,0.03,0.03,0.03], 'Sí', 'Valor adoptado (decisión del 2026-12-24); se fija, no se usa mediana'),
   ('DK', '4mm glass', [0.30,0.20,0.10,0.07,0.05,0.02], 'No', 'Referencia; ver «Inconsistencias»'),
   ('DK', '6mm glass', [0.10,0.06,0.04,0.03,0.02,0.02], 'No', 'Referencia'),
   ('SEN', 'Glass: window', [0.35,0.25,0.18,0.12,0.07,0.04], 'No', 'Referencia'),
   ('FADU', 'Vidrio', [0.03,0.02,0.02,0.01,0.07,0.04], 'No', 'Forma no coincide con ninguna fuente')]),
 ('Superficie dura (tablero)', 'Parquet de madera sobre contrapiso', 'Tablero de melamina o acrílico con marco de aluminio', 'α por m²', [
   ('V08', 'Walls, hard surfaces average', [0.02,0.02,0.03,0.03,0.04,0.05], 'Sí', ''),
   ('DK', 'Smooth concrete, painted or glazed', [0.01,0.01,0.01,0.02,0.02,0.02], 'Sí', 'Superficie lisa y dura equivalente')]),
 ('Pupitre de concha plástica', 'Butaca bien tapizada', 'Pupitre de concha de polipropileno, estructura de tubo metálico y paleta laminada', 'm² por unidad', [
   ('V08', 'Unoccupied plastic chairs (α a 2 sillas/m² × 0,5 m²/silla)', [0.03,0.05,0.05,0.10,0.15,0.10], 'Sí', 'Convertido a m² por silla: α × 0,5'),
   ('V08', 'Wooden chairs without cushion (α × 0,5 m²/silla)', [0.025,0.04,0.05,0.06,0.06,0.06], 'Sí', 'Convertido a m² por silla'),
   ('SP17', 'Chair without sound absorbing pad (ISO 354)', [0.04,0.02,0.02,0.03,0.04,0.02], 'Sí', 'Ensayo real; silla sin paleta'),
   ('FADU', 'Butaca bien tapizada', [0.15,0.25,0.40,0.45,0.45,0.40], 'No', 'No corresponde al mobiliario real')]),
 ('Ventana abierta', 'Ventana abierta', 'Vano abierto de ventana (tipos 1, 3, 9 y 14)', 'α por m²', [
   ('MAN', 'Ventana abierta', [1,1,1,1,1,1], 'Sí', '')]),
 ('Mesa del docente', 'Madera compensada sin cámara', 'Mesa de tablero aglomerado o laminado con patas metálicas', 'Se conserva', [
   ('FADU', 'Madera compensada sin cámara', [0.05,0.06,0.06,0.10,0.10,0.10], 'Sí', 'Se conserva por decisión del 2026-12-24')]),
]
wb = Workbook()
ws = wb.active; ws.title = 'Leeme'
txt = [('Base de materiales propuesta — Room Acoustic (Bloque H)', B), ('Fecha: 2026-12-24. Estado: propuesta para aprobación; el software NO usa todavía estos valores.', AR), ('', AR),
 ('Hojas:', B), ('• Fuentes: catálogo de fuentes con cita y enlace.', AR),
 ('• Valores_por_fuente: cada valor encontrado, con la fuente, el nombre original y si entra en la mediana.', AR),
 ('• Propuesta: valor propuesto por material = MEDIANA, banda por banda, de las filas marcadas «Sí» (fórmulas).', AR), ('', AR),
 ('Criterio:', B), ('1. El material se describe por lo que se ve en las aulas (fotos del Anexo 5 del estudio de 2020).', AR),
 ('2. Se buscan varias fuentes publicadas; la mediana reduce el peso de un valor extremo.', AR),
 ('3. Los duplicados exactos de otra fuente se marcan «No» para no contarlos dos veces.', AR),
 ('4. Vidrio, ventana abierta y mesa del docente se fijan por decisión del equipo (2026-12-24).', AR),
 ('5. Celdas amarillas en Valores_por_fuente: columna «Entra en la mediana»; se puede cambiar y la propuesta se recalcula.', AR), ('', AR),
 ('Pendiente: contrastar con la base del PTB (más de 2000 registros), cuya descarga está bloqueada desde el entorno de trabajo.', AR)]
for i, (t, f) in enumerate(txt, 1):
    c = ws.cell(row=i, column=1, value=t); c.font = f
ws.column_dimensions['A'].width = 120
wf = wb.create_sheet('Fuentes')
for j, h in enumerate(['Id', 'Referencia', 'Tipo de fuente', 'Enlace'], 1):
    c = wf.cell(row=1, column=j, value=h); c.font = HF; c.fill = H; c.border = BD
for i, r in enumerate(FUENTES, 2):
    for j, v in enumerate(r, 1):
        c = wf.cell(row=i, column=j, value=v); c.font = AR; c.border = BD; c.alignment = Alignment(wrap_text=True, vertical='top')
for col, w in zip('ABCD', [8, 90, 30, 60]): wf.column_dimensions[col].width = w
wv = wb.create_sheet('Valores_por_fuente')
hdr = ['Material propuesto', 'Fuente', 'Nombre en la fuente', 'Unidad', '125 Hz', '250 Hz', '500 Hz', '1000 Hz', '2000 Hz', '4000 Hz', 'Entra en la mediana', 'Nota', 'Aux 125', 'Aux 250', 'Aux 500', 'Aux 1000', 'Aux 2000', 'Aux 4000']
for j, h in enumerate(hdr, 1):
    c = wv.cell(row=1, column=j, value=h); c.font = HF; c.fill = H; c.border = BD; c.alignment = Alignment(wrap_text=True)
rows = {}; r = 2
for mat, sw, desc, unit, vals in MAT:
    start = r
    for src, name, v, use, note in vals:
        line = [mat, src, name, unit] + v + [use, note]
        for j, x in enumerate(line, 1):
            c = wv.cell(row=r, column=j, value=x); c.font = AR; c.border = BD
            if 5 <= j <= 10: c.number_format = '0.000'
            if j == 11: c.fill = Y
        for k in range(6):  # columnas auxiliares M:R = valor si entra en la mediana
            col = get_column_letter(5+k)
            c = wv.cell(row=r, column=13+k, value=f'=IF($K{r}="Sí",{col}{r},"")'); c.font = AR; c.number_format = '0.000'
        r += 1
    rows[mat] = (start, r-1)
for col, w in zip('ABCDEFGHIJKL', [36, 8, 52, 14, 8, 8, 8, 8, 8, 8, 12, 50]): wv.column_dimensions[col].width = w
wv.freeze_panes = 'E2'
wp = wb.create_sheet('Propuesta')
hp = ['Material propuesto', 'Nombre actual en el software', 'Descripción real', 'Unidad', '125 Hz', '250 Hz', '500 Hz', '1000 Hz', '2000 Hz', '4000 Hz', 'Fuentes que entran', 'Criterio']
for j, h in enumerate(hp, 1):
    c = wp.cell(row=1, column=j, value=h); c.font = HF; c.fill = H; c.border = BD; c.alignment = Alignment(wrap_text=True)
FIJOS = {'Vidrio de ventana', 'Ventana abierta', 'Mesa del docente'}
for i, (mat, sw, desc, unit, vals) in enumerate(MAT, 2):
    a, b = rows[mat]
    for j, v in enumerate([mat, sw, desc, unit], 1):
        c = wp.cell(row=i, column=j, value=v); c.font = AR; c.border = BD; c.alignment = Alignment(wrap_text=True, vertical='top')
    for k in range(6):
        col = get_column_letter(5+k)
        if mat in FIJOS:
            f = f"=Valores_por_fuente!{col}{a}"
        else:
            aux = get_column_letter(13+k)
            f = f'=MEDIAN(Valores_por_fuente!{aux}{a}:{aux}{b})'
        c = wp.cell(row=i, column=5+k, value=f); c.font = AR; c.border = BD; c.number_format = '0.000'
    c = wp.cell(row=i, column=11, value=f'=COUNTIF(Valores_por_fuente!$K${a}:$K${b},"Sí")'); c.font = AR; c.border = BD
    c = wp.cell(row=i, column=12, value='Valor fijado por decisión del equipo (2026-12-24)' if mat in FIJOS else 'Mediana por banda de las fuentes marcadas «Sí»'); c.font = AR; c.border = BD
for col, w in zip('ABCDEFGHIJKL', [36, 34, 60, 14, 9, 9, 9, 9, 9, 9, 10, 40]): wp.column_dimensions[col].width = w
wp.freeze_panes = 'E2'
wb.move_sheet('Propuesta', offset=-2)
wb.save(out)
