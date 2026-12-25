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
 ('V08', 'VORLÄNDER, Michael. Auralization: Fundamentals of Acoustics, Modelling, Simulation, Algorithms and Acoustic Virtual Reality. Berlín: Springer, 2008. Anexo de tablas de absorción. Valores transcritos en pyroomacoustics v0.11.1 (data/materials.json); el código del paquete declara que provienen de ese anexo.', 'Libro de texto (anexo de datos)', 'https://pyroomacoustics.readthedocs.io/en/latest/pyroomacoustics.materials.database.html'),
 ('C98', 'CARRIÓN ISBERT, Antoni. Diseño acústico de espacios arquitectónicos. Barcelona: Edicions UPC, 1998. Tabla 2.1 (p. 73), apartado 2.2.3 y tablas 2.2–2.4.', 'Libro de texto universitario', 'https://core.ac.uk/download/41821071.pdf'),
 ('DK', 'DATAKUSTIK / akustik.ua. Absorption coefficients (tabla por material, 125–4000 Hz).', 'Compilación técnica de fabricante de software', 'https://eclass.uth.gr/modules/document/file.php/ARCH_U_109/ENG_datakoustik_web_absorption_data_eng.pdf'),
 ('OLS', 'OLSON, H. F. Music, Physics and Engineering. Nueva York: Dover, 1967, p. 271 (tabla reproducida por Simon Fraser University).', 'Libro (tabla reproducida)', 'https://www.sfu.ca/sonic-studio-webdav/cmns/Handbook/Absorption_Coefficient.html'),
 ('SEN', 'SENGPIEL, Eberhard. Absorption coefficients (tabla clásica), 2014.', 'Compilación técnica', 'https://sengpielaudio.com/calculator-RT60Coeff.htm'),
 ('SP17', 'SP TECHNICAL RESEARCH INSTITUTE OF SWEDEN. Informe 6P10120, 2017-01-20: área de absorción equivalente por silla, ensayo ISO 354 (laboratorio acreditado ISO/IEC 17025).', 'Ensayo de laboratorio', 'https://www.skandiform.se/media/3331/decibel_report.pdf'),
 ('ASA', 'ACOUSTICAL SOCIETY OF AMERICA. Classroom Acoustics for Architects, Anexo E: mobiliario ≈ 5 % del área de piso; absorción de un estudiante adulto ≈ 0,55 m² (500–2000 Hz).', 'Guía técnica', 'https://acousticalsociety.org/wp-content/uploads/2022/01/Classroom_Acoustics_for_Architects_4_18_15.pdf'),
 ('HOD94', 'HODGSON, Murray. UBC-Classroom Acoustical Survey. Canadian Acoustics, 1994, vol. 22, no. 4, p. 3–10. Absorción medida por persona en aulas: de 0,4 a 1,1 m² según la banda.', 'Artículo (mediciones en aulas)', 'https://jcaa.caa-aca.ca/index.php/jcaa/article/download/911/629/1019'),
 ('FGC', 'FIBERGLASS COLOMBIA S.A. Ficha EDC-019, Serie 700, lana de vidrio 48 kg/m³, coeficientes de absorción (ASTM C423), rev. 2005.', 'Ficha técnica de fabricante colombiano', 'https://www.scribd.com/document/469389475/EDC-SERIE-700'),
 ('FADU', 'Tabla actual del software (Datos/coefs_absorcion.xlsx), derivada de la compilación «Tablas de Absorción» del curso de Acondicionamiento Acústico, FADU, Universidad de la República (Uruguay). Sin fuente primaria declarada.', 'Compilación académica secundaria', ''),
 ('MAN', 'Definición: una abertura absorbe toda la energía incidente, α = 1 (1 sabin por m²). Carrión 1998, apartado 2.2.3; Everest, The Master Handbook of Acoustics.', 'Definición física', 'https://www.globalspec.com/reference/68978/203279/evaluation-of-sound-absorption'),
 ('PTB', 'PHYSIKALISCH-TECHNISCHE BUNDESANSTALT (PTB, instituto nacional de metrología de Alemania). The Room Acoustics Absorption Coefficient Database, archivo abstab_wf.xls (más de 2500 registros, cada uno con su referencia primaria). En «Nombre en la fuente» se indica el número de registro y la referencia primaria declarada.', 'Base de datos de instituto de metrología (compila fuentes primarias)', 'https://www.ptb.de/cms/ptb/fachabteilungen/abt1/fb-16/ag-163/absorption-coefficient-database.html'),
 ('NTC', 'ICONTEC. NTC 4595:2025 Planeamiento y diseño para instalaciones y ambientes escolares, numeral 8.4.8 y Tabla 21 (TR a 500, 1000 y 2000 Hz con media ocupación). No incluye tabla de coeficientes.', 'Norma colombiana', 'https://www.mineducacion.gov.co/1780/articles-355996_recurso_14.pdf'),
]
S, N = 'Sí', 'No'
# (nombre propuesto, nombre actual o «(nuevo)», categoría, descripción, unidad, acción, [(fuente, nombre original, valores, entra, nota)])
MAT = [
 # ---------- Superficies duras de muros y techos ----------
 ('Revoque liso pintado', '(nuevo)', 'Muros', 'Revoque de mortero liso pintado sobre mampostería (paredes del Bloque H, pisos 2 a 5)', 'α por m²', 'Agregar', [
   ('C98','Ladrillo revestido con yeso',[0.02,0.02,0.02,0.03,0.04,0.04],S,''),
   ('DK','Painted plaster surface on masonry wall',[0.02,0.02,0.02,0.02,0.02,0.02],S,''),
   ('DK','Lime cement plaster on masonry wall',[0.02,0.02,0.03,0.04,0.05,0.05],S,''),
   ('SEN','Plaster: smooth on tile/brick',[0.013,0.015,0.02,0.03,0.04,0.05],S,''),
   ('V08','Walls, rendered brickwork',[0.01,0.02,0.02,0.03,0.03,0.04],S,''),
   ('DK','Plaster on solid wall',[0.04,0.05,0.06,0.08,0.04,0.06],S,'Mismo valor que «Revoque de cal y arena» actual')]),
 ('Revoque rugoso pintado', '(nuevo)', 'Muros', 'Revoque con textura rugosa, pintado (paredes del primer piso)', 'α por m²', 'Agregar', [
   ('V08','Brick wall, stuccoed with a rough finish',[0.03,0.03,0.03,0.04,0.05,0.07],S,''),
   ('V08','Rough lime wash',[0.02,0.03,0.04,0.05,0.04,0.03],S,''),
   ('DK','Plaster, lime or gypsum on solid backing',[0.03,0.03,0.02,0.03,0.04,0.05],S,''),
   ('FADU','Revoque rugoso',[0.03,0.03,0.06,0.08,0.04,0.06],S,'')]),
 ('Revoque de cal y arena', 'Revoque de cal y arena', 'Muros', 'Revoque de cal y arena sin pintar sobre muro macizo', 'α por m²', 'Mantener (fuente identificada)', [
   ('DK','Plaster on solid wall',[0.04,0.05,0.06,0.08,0.04,0.06],S,'Coincide exactamente con el valor actual'),
   ('FADU','Revoque de cal y arena',[0.04,0.05,0.06,0.08,0.04,0.06],N,'Duplicado de DK')]),
 ('Revoque rugoso', 'Revoque rugoso', 'Muros', 'Revoque rugoso sin pintar', 'α por m²', 'Mantener (fuente única)', [
   ('FADU','Revoque rugoso',[0.03,0.03,0.06,0.08,0.04,0.06],S,'No se encontró una segunda fuente con el mismo espectro')]),
 ('Yeso sobre metal desplegado', 'Yeso sobre metal desplegado', 'Muros', 'Enlucido de yeso sobre malla de metal desplegado', 'α por m²', 'Mantener (fuente única)', [
   ('FADU','Yeso sobre metal desplegado',[0.04,0.04,0.04,0.06,0.06,0.03],S,'')]),
 ('Ladrillo visto pintado', 'Ladrillo visto pintado', 'Muros', 'Ladrillo a la vista con juntas enrasadas, pintado', 'α por m²', 'Mantener (verificado)', [
   ('V08','Smooth brickwork with flush pointing, painted',[0.01,0.01,0.02,0.02,0.02,0.02],S,'Coincide exactamente'),
   ('FADU','Ladrillo visto pintado',[0.01,0.01,0.02,0.02,0.02,0.02],N,'Duplicado de V08')]),
 ('Ladrillo visto sin pintar', 'Ladrillo visto sin pintar', 'Muros', 'Ladrillo a la vista sin pintar', 'α por m²', 'Mantener (fuente única)', [
   ('FADU','Ladrillo visto sin pintar',[0.02,0.02,0.03,0.04,0.05,0.05],S,'')]),
 ('Bloque de concreto sin acabado', '(nuevo)', 'Muros', 'Bloque de concreto poroso a la vista, sin pintar ni revocar', 'α por m²', 'Agregar', [
   ('DK','Porous concrete blocks (no surface finish)',[0.05,0.05,0.05,0.08,0.14,0.20],S,'Fuente única')]),
 ('Hormigón pintado', 'Hormigón pintado', 'Muros/techo', 'Concreto liso pintado', 'α por m²', 'Mantener (verificado)', [
   ('DK','Smooth concrete, painted or glazed',[0.01,0.01,0.01,0.02,0.02,0.02],S,'Coincide exactamente'),
   ('FADU','Hormigón pintado',[0.01,0.01,0.01,0.02,0.02,0.02],N,'Duplicado de DK')]),
 ('Hormigón sin pintar', 'Hormigón sin pintar', 'Muros/techo', 'Concreto liso sin pintar (losa lisa)', 'α por m²', 'Actualizar (mediana)', [
   ('V08','Smooth unpainted concrete',[0.01,0.01,0.02,0.02,0.02,0.05],S,''),
   ('DK','Smooth unpainted concrete',[0.01,0.01,0.02,0.02,0.02,0.05],S,'Puede compartir origen con V08'),
   ('OLS','Concrete, unpainted',[0.010,0.012,0.016,0.019,0.023,0.035],S,''),
   ('FADU','Hormigón sin pintar',[0.01,0.01,0.02,0.02,0.02,0.04],S,'')]),
 ('Hormigón normal', 'Hormigón normal', 'Muros/techo', 'Igual a «Hormigón sin pintar» (duplicado en la tabla actual)', 'α por m²', 'Fusionar con «Hormigón sin pintar» (decisión pendiente)', [
   ('V08','Smooth unpainted concrete',[0.01,0.01,0.02,0.02,0.02,0.05],S,''),
   ('DK','Smooth unpainted concrete',[0.01,0.01,0.02,0.02,0.02,0.05],S,''),
   ('OLS','Concrete, unpainted',[0.010,0.012,0.016,0.019,0.023,0.035],S,''),
   ('FADU','Hormigón normal',[0.01,0.01,0.02,0.02,0.02,0.04],S,'Valores idénticos a «Hormigón sin pintar»')]),
 ('Hormigón rústico', 'Hormigón rústico', 'Muros/techo', 'Losa de concreto a la vista con marcas de formaleta', 'α por m²', 'Mantener (verificado)', [
   ('V08','Rough concrete',[0.02,0.03,0.03,0.03,0.04,0.07],S,''),
   ('DK','Rough concrete',[0.02,0.03,0.03,0.03,0.04,0.07],S,''),
   ('C98','Hormigón macizo',[0.02,0.02,0.02,0.03,0.04,0.04],S,''),
   ('FADU','Hormigón rústico',[0.02,0.03,0.03,0.03,0.04,0.07],N,'Duplicado de V08')]),
 ('Hormigón rasado o monolítico', 'Hormigón rasado o monolítico', 'Pisos', 'Piso de concreto macizo afinado', 'α por m²', 'Mantener (verificado)', [
   ('C98','Hormigón macizo',[0.02,0.02,0.02,0.03,0.04,0.04],S,'Coincide exactamente'),
   ('FADU','Hormigón rasado o monolítico',[0.02,0.02,0.02,0.03,0.04,0.04],N,'Duplicado de C98')]),
 # ---------- Techos livianos ----------
 ('Cielorraso de placas de yeso 13 mm + espacio aire', 'Cielorraso de placas de yeso 13 mm + espacio aire', 'Techos', 'Cielorraso suspendido de placas de yeso, cámara de aire sin absorbente', 'α por m²', 'Actualizar (mediana)', [
   ('V08','Plasterboard ceiling on battens with large air-space above',[0.20,0.15,0.10,0.08,0.04,0.02],S,''),
   ('DK','Plasterboard on frame, 100mm airspace',[0.30,0.12,0.08,0.06,0.06,0.05],S,''),
   ('FADU','Cielorraso de placas de yeso 13 mm + espacio aire',[0.12,0.10,0.05,0.05,0.05,0.05],S,'')]),
 ('Cielorraso de placas de yeso 25 mm + espacio aire', 'Cielorraso de placas de yeso 25 mm + espacio aire', 'Techos', 'Cielorraso de placas de yeso gruesas con cámara de aire', 'α por m²', 'Mantener (fuente única)', [
   ('FADU','Cielorraso de placas de yeso 25 mm + espacio aire',[0.10,0.08,0.05,0.05,0.04,0.04],S,'')]),
 ('Placa de yeso 12 mm sobre perfiles, cámara 10 cm', 'Placa de yeso (Durlock) 12 mm a 10 cm', 'Muros/techo', 'Placa de yeso de 12 mm sobre perfiles, cámara de aire (en Colombia: drywall tipo Gyplac o Knauf)', 'α por m²', 'Mantener valores (verificado); renombrar sin marca', [
   ('DK','Plasterboard on 50mm battens',[0.29,0.10,0.05,0.04,0.07,0.09],S,'Coincide exactamente'),
   ('FADU','Placa de yeso (Durlock) 12 mm a 10 cm',[0.29,0.10,0.05,0.04,0.07,0.09],N,'Duplicado de DK')]),
 ('Cielo raso de placas de fibra mineral', '(nuevo)', 'Techos', 'Cielo raso suspendido de placas acústicas de fibra mineral (habitual en aulas renovadas)', 'α por m²', 'Agregar', [
   ('V08','Fissured ceiling tile',[0.49,0.53,0.53,0.75,0.92,0.99],S,'Fuente única; para un producto concreto usar su ficha ASTM C423 / ISO 354')]),
 # ---------- Pisos ----------
 ('Baldosa cerámica', '(nuevo)', 'Pisos', 'Baldosa cerámica (gres) con juntas de cemento (pisos del Bloque H)', 'α por m²', 'Agregar', [
   ('V08','Ceramic tiles with a smooth surface',[0.01,0.01,0.01,0.02,0.02,0.02],S,''),
   ('DK','Ceramic tiles with smooth surface',[0.01,0.01,0.01,0.02,0.02,0.02],S,''),
   ('V08','Marble floor',[0.01,0.01,0.01,0.02,0.02,0.02],S,'')]),
 ('Mármol o azulejo', 'Mármol o azulejo', 'Pisos/muros', 'Mármol o azulejo cerámico liso', 'α por m²', 'Actualizar (mediana)', [
   ('V08','Marble floor',[0.01,0.01,0.01,0.02,0.02,0.02],S,''),
   ('V08','Ceramic tiles with a smooth surface',[0.01,0.01,0.01,0.02,0.02,0.02],S,''),
   ('FADU','Mármol o azulejo',[0.01,0.01,0.01,0.01,0.01,0.01],S,'')]),
 ('Parquet', 'Parquet', 'Pisos', 'Parquet de madera pegado', 'α por m²', 'Mantener (verificado en orden de magnitud)', [
   ('FADU','Parquet',[0.04,0.04,0.07,0.06,0.07,0.07],S,''),
   ('V08','Audience floor, 2 layers, 33 mm on sleepers over concrete',[0.09,0.06,0.05,0.05,0.05,0.04],N,'Montaje distinto; solo referencia')]),
 ('Parquet de madera sobre contrapiso', 'Parquet de madera sobre contrapiso', 'Pisos', 'Parquet sobre contrapiso (no es un tablero de aula)', 'α por m²', 'Mantener (fuente única)', [
   ('FADU','Parquet de madera sobre contrapiso',[0.02,0.03,0.04,0.05,0.05,0.05],S,'')]),
 ('Parquet sobre asfalto', 'Parquet sobre asfalto', 'Pisos', 'Parquet sobre base asfáltica', 'α por m²', 'Mantener (fuente única)', [
   ('FADU','Parquet sobre asfalto',[0.05,0.03,0.06,0.09,0.10,0.22],S,'')]),
 ('Parquet sobre listones', 'Parquet sobre listones', 'Pisos', 'Piso de madera sobre listones o durmientes', 'α por m²', 'Actualizar (mediana)', [
   ('FADU','Parquet sobre listones',[0.20,0.15,0.12,0.10,0.10,0.07],S,''),
   ('DK','Wooden floor on joists',[0.15,0.11,0.10,0.07,0.06,0.07],S,''),
   ('V08','16 mm wood on 40 mm studs',[0.18,0.12,0.10,0.09,0.08,0.07],S,'')]),
 ('Alfombra de goma 0,5 cm', 'Alfombra de goma 0,5 cm', 'Pisos', 'Alfombra de caucho de 5 mm sobre concreto', 'α por m²', 'Corregir 2000 Hz', [
   ('V08','5 mm rubber carpet on concrete',[0.04,0.04,0.08,0.12,0.10,0.10],S,'Coincide en 5 de 6 bandas'),
   ('FADU','Alfombra de goma 0,5 cm',[0.04,0.04,0.08,0.12,0.03,0.10],N,'El 0,03 en 2000 Hz parece error de transcripción')]),
 ('Alfombra de lana 1,2 kg/m²', 'Alfombra de lana 1,2 kg/m²', 'Pisos', 'Alfombra de lana liviana', 'α por m²', 'Mantener (fuente única)', [
   ('FADU','Alfombra de lana 1,2 kg/m²',[0.10,0.16,0.11,0.30,0.50,0.47],S,'')]),
 ('Alfombra de lana 2,3 kg/m²', 'Alfombra de lana 2,3 kg/m²', 'Pisos', 'Alfombra de lana pesada', 'α por m²', 'Mantener (fuente única)', [
   ('FADU','Alfombra de lana 2,3 kg/m²',[0.17,0.18,0.21,0.50,0.63,0.83],S,'')]),
 # ---------- Vidrio, aberturas y puertas ----------
 ('Vidrio', 'Vidrio', 'Aberturas', 'Vidrio sencillo de ventana en marco de aluminio', 'α por m²', 'Actualizar (decisión del equipo)', [
   ('V08','Glass window, 0.68 kg/m2',[0.10,0.05,0.04,0.03,0.03,0.03],S,'Valor adoptado'),
   ('DK','6mm glass',[0.10,0.06,0.04,0.03,0.02,0.02],N,'Referencia'),
   ('FADU','Vidrio',[0.03,0.02,0.02,0.01,0.07,0.04],N,'Espectro sin respaldo en ninguna fuente')]),
 ('Vidrio de 4 mm', '(nuevo)', 'Aberturas', 'Vidrio delgado de 4 mm (vibra y absorbe más en graves)', 'α por m²', 'Agregar (opción para el módulo 1)', [
   ('DK','4mm glass',[0.30,0.20,0.10,0.07,0.05,0.02],S,'Fuente única')]),
 ('Ventana abierta', 'Ventana abierta', 'Aberturas', 'Vano abierto', 'α por m²', 'Mantener (definición)', [
   ('MAN','Ventana abierta',[1,1,1,1,1,1],S,'')]),
 ('Puerta de madera maciza', '(nuevo)', 'Aberturas', 'Puerta de madera maciza', 'α por m²', 'Agregar', [
   ('V08','Solid wooden door',[0.14,0.10,0.06,0.08,0.10,0.10],S,'Fuente única')]),
 ('Persiana vertical semiabierta', '(nuevo)', 'Aberturas', 'Persiana vertical a 15 cm de la ventana, lamas a 45°', 'α por m²', 'Agregar', [
   ('V08','Vertical blinds, 15 cm from wall, half opened (45°)',[0.03,0.09,0.24,0.46,0.79,0.76],S,'Fuente única')]),
 ('Superficie dura (tablero)', '(nuevo)', 'Objetos adheridos', 'Tablero de melamina o acrílico con marco de aluminio', 'α por m²', 'Agregar', [
   ('V08','Walls, hard surfaces average',[0.02,0.02,0.03,0.03,0.04,0.05],S,''),
   ('DK','Smooth concrete, painted or glazed',[0.01,0.01,0.01,0.02,0.02,0.02],S,'')]),
 # ---------- Maderas y paneles ----------
 ('Madera en paneles (a 5 cm de la pared)', 'Madera en paneles (a 5 cm de la pared)', 'Revestimientos', 'Revestimiento de madera delgada sobre bastidor con cámara', 'α por m²', 'Actualizar (mediana)', [
   ('FADU','Madera en paneles (a 5 cm de la pared)',[0.30,0.25,0.20,0.17,0.15,0.10],S,''),
   ('V08','Wooden lining, 12 mm fixed on frame',[0.27,0.23,0.22,0.15,0.10,0.07],S,'')]),
 ('Madera aglomerada en panel', 'Madera aglomerada en panel', 'Revestimientos', 'Panel absorbente de fibra de madera aglomerada (no tablero liso)', 'α por m²', 'Mantener (fuente única); aclarar descripción', [
   ('FADU','Madera aglomerada en panel',[0.47,0.52,0.50,0.55,0.58,0.60],S,'Es un material poroso; no usar para muebles')]),
 ('Madera compensada sin cámara', 'Madera compensada sin cámara', 'Mobiliario', 'Mesa del docente (se conserva por decisión del equipo)', 'Se conserva', 'Mantener (decisión del equipo)', [
   ('FADU','Madera compensada sin cámara',[0.05,0.06,0.06,0.10,0.10,0.10],S,'')]),
 # ---------- Absorbentes ----------
 ('Lana de vidrio (fieltro 14 kg/m³) 25 mm', 'Lana de vidrio (fieltro 14 kg/m³) 25 mm', 'Absorbentes', 'Fieltro liviano de lana de vidrio', 'α por m²', 'Mantener (fuente única)', [('FADU','Lana de vidrio (fieltro 14 kg/m³) 25 mm',[0.15,0.25,0.40,0.50,0.65,0.70],S,'')]),
 ('Lana de vidrio (fieltro 14 kg/m³) 50 mm', 'Lana de vidrio (fieltro 14 kg/m³) 50 mm', 'Absorbentes', 'Fieltro liviano de lana de vidrio', 'α por m²', 'Mantener (fuente única)', [('FADU','Lana de vidrio (fieltro 14 kg/m³) 50 mm',[0.25,0.45,0.70,0.80,0.85,0.85],S,'')]),
 ('Lana de vidrio (panel 35 kg/m³) 25 mm', 'Lana de vidrio (panel 35 kg/m³) 25 mm', 'Absorbentes', 'Panel rígido de lana de vidrio', 'α por m²', 'Mantener (fuente única)', [('FADU','Lana de vidrio (panel 35 kg/m³) 25 mm',[0.20,0.40,0.80,0.90,1.00,1.00],S,'')]),
 ('Lana de vidrio (panel 35 kg/m³) 50 mm', 'Lana de vidrio (panel 35 kg/m³) 50 mm', 'Absorbentes', 'Panel rígido de lana de vidrio', 'α por m²', 'Mantener (fuente única)', [('FADU','Lana de vidrio (panel 35 kg/m³) 50 mm',[0.30,0.75,1.00,1.00,1.00,1.00],S,'')]),
 ('Lana de vidrio 48 kg/m³ 25 mm', '(nuevo)', 'Absorbentes', 'Panel de lana de vidrio 48 kg/m³, 25 mm, sin recubrimiento (datos de fabricante colombiano, ver fuente FGC)', 'α por m²', 'Agregar', [('FGC','1" unfaced, 48 kg/m³',[0.06,0.25,0.62,0.91,0.99,0.98],S,'Montaje A (sobre superficie rígida)')]),
 ('Lana de vidrio 48 kg/m³ 50 mm', '(nuevo)', 'Absorbentes', 'Panel de lana de vidrio 48 kg/m³, 50 mm, sin recubrimiento (datos de fabricante colombiano, ver fuente FGC)', 'α por m²', 'Agregar', [('FGC','2" unfaced, 48 kg/m³',[0.18,0.71,1.12,1.12,1.03,1.02],S,'Valores > 1 por efecto de borde en el ensayo')]),
 ('Espuma acústica de poliuretano tipo A 35 mm', 'Espuma de poliuretano (Fonac) 35 mm', 'Absorbentes', 'Espuma acústica de poliuretano; tipo A = datos del producto Fonac (se identifica solo en la fuente)', 'α por m²', 'Mantener valores (fuente única); renombrar sin marca', [('FADU','Fonac 35 mm',[0.11,0.14,0.36,0.82,0.90,0.97],S,'')]),
 ('Espuma acústica de poliuretano tipo A 50 mm', 'Espuma de poliuretano (Fonac) 50 mm', 'Absorbentes', 'Espuma acústica de poliuretano; tipo A = datos del producto Fonac (se identifica solo en la fuente)', 'α por m²', 'Mantener valores (fuente única); renombrar sin marca', [('FADU','Fonac 50 mm',[0.15,0.25,0.50,0.94,0.92,0.99],S,'')]),
 ('Espuma acústica de poliuretano tipo A 75 mm', 'Espuma de poliuretano (Fonac) 75 mm', 'Absorbentes', 'Espuma acústica de poliuretano; tipo A = datos del producto Fonac (se identifica solo en la fuente)', 'α por m²', 'Mantener valores (fuente única); renombrar sin marca', [('FADU','Fonac 75 mm',[0.17,0.44,0.99,1.03,1.00,0.99],S,'Valor > 1 en 1000 Hz')]),
 ('Espuma acústica de poliuretano tipo B 35 mm', 'Espuma de poliuretano (Sonex) 35 mm', 'Absorbentes', 'Espuma acústica de poliuretano; tipo B = datos del producto Sonex (se identifica solo en la fuente)', 'α por m²', 'Mantener valores (fuente única); renombrar sin marca', [('FADU','Sonex 35 mm',[0.06,0.20,0.45,0.71,0.95,0.89],S,'')]),
 ('Espuma acústica de poliuretano tipo B 50 mm', 'Espuma de poliuretano (Sonex) 50 mm', 'Absorbentes', 'Espuma acústica de poliuretano; tipo B = datos del producto Sonex (se identifica solo en la fuente)', 'α por m²', 'Mantener valores (fuente única); renombrar sin marca', [('FADU','Sonex 50 mm',[0.07,0.32,0.72,0.88,0.97,1.01],S,'Valor > 1 en 4000 Hz')]),
 ('Espuma acústica de poliuretano tipo B 75 mm', 'Espuma de poliuretano (Sonex) 75 mm', 'Absorbentes', 'Espuma acústica de poliuretano; tipo B = datos del producto Sonex (se identifica solo en la fuente)', 'α por m²', 'Mantener valores (fuente única); renombrar sin marca', [('FADU','Sonex 75 mm',[0.13,0.53,0.90,1.07,1.07,1.07],S,'Valores > 1')]),
 ('Cortina 338 g/m²', 'Cortina 338 g/m²', 'Textiles', 'Cortina liviana colgada lisa', 'α por m²', 'Mantener (fuente única; coherente con OLS)', [
   ('FADU','Cortina 338 g/m²',[0.03,0.04,0.11,0.17,0.24,0.35],S,''),
   ('OLS','Draperies hung straight, cotton 10 oz/yd²',[0.04,0.05,0.11,0.18,0.30,0.44],N,'Tela distinta; solo referencia')]),
 ('Cortina 475 g/m² fruncida al 50%', 'Cortina 475 g/m² fruncida al 50%', 'Textiles', 'Cortina media fruncida al 50 %', 'α por m²', 'Mantener (fuente única)', [
   ('FADU','Cortina 475 g/m² fruncida al 50%',[0.07,0.31,0.49,0.75,0.70,0.60],S,'')]),
 # ---------- Mobiliario y ocupantes (por unidad) ----------
 ('Pupitre de concha plástica', '(nuevo)', 'Mobiliario (por unidad)', 'Pupitre de concha de polipropileno, estructura metálica y paleta (sillas del Bloque H)', 'm² por unidad', 'Agregar', [
   ('V08','Unoccupied plastic chairs (α a 2 sillas/m² × 0,5 m²)',[0.03,0.05,0.05,0.10,0.15,0.10],S,'Convertido a m² por silla'),
   ('V08','Wooden chairs without cushion (α × 0,5 m²)',[0.025,0.04,0.05,0.06,0.06,0.06],S,'Convertido a m² por silla'),
   ('SP17','Chair without sound absorbing pad (ISO 354)',[0.04,0.02,0.02,0.03,0.04,0.02],S,'Ensayo real; silla sin paleta')]),
 ('Butaca bien tapizada', 'Butaca bien tapizada', 'Mobiliario (por unidad)', 'Butaca de auditorio tapizada, desocupada (no existe en el Bloque H)', 'm² por unidad', 'Actualizar (mediana) y declarar unidad', [
   ('V08','Heavily upholstered seats, unoccupied (α × 0,5 m²)',[0.35,0.38,0.405,0.42,0.42,0.405],S,'Convertido a m² por butaca'),
   ('V08','Medium upholstered concert chairs, empty (α × 0,5 m²)',[0.245,0.33,0.40,0.44,0.41,0.35],S,'Convertido a m² por butaca'),
   ('FADU','Butaca bien tapizada',[0.15,0.25,0.40,0.45,0.45,0.40],S,'Unidad no declarada en la fuente')]),
 ('Persona sentada (estudiante) con su silla', '(nuevo)', 'Ocupantes (por unidad)', 'Estudiante adulto sentado en silla dura; reemplaza al pupitre vacío cuando el puesto está ocupado', 'm² por unidad', 'Agregar (para el cálculo con ocupación de la NTC 4595)', [
   ('V08','Audience on wooden chairs, 1 per m² (α × 1 m²)',[0.16,0.24,0.56,0.69,0.81,0.78],S,'Promedio 500–2000 Hz: 0,69 m²; ASA da 0,55 m² y Hodgson ~0,74 m² (comprobación)')]),
]

# ---------- Contraste con la base del PTB (2026-12-24) ----------
P = lambda no, ref, desc: f'PTB n.º {no} — {desc} [{ref}]'
PTB_ADD = {
 'Revoque liso pintado': [('PTB', P(328,'J. Meyer, Kirchenakustik','Putz auf Mauerwerk, glatte Oberfläche'), [0.02,0.02,0.03,0.04,0.05,0.05], S, ''),
                          ('PTB', P(346,'Kristensen / SBI','Painted plaster surface'), [0.02,0.02,0.02,0.02,0.02,0.02], N, 'Mismo dato que DK; no se cuenta dos veces'),
                          ('PTB', P(48,'Karlen','Brickwall with a smooth troweled finish'), [0.02,0.02,0.03,0.04,0.05,0.05], S, '')],
 'Revoque rugoso pintado': [('PTB', P(49,'Karlen','Brickwall, stuccoed with a rough finish'), [0.03,0.03,0.03,0.04,0.05,0.07], N, 'Mismo dato que V08')],
 'Revoque rugoso': [('PTB', P(329,'J. Meyer, Kirchenakustik','Putz auf Mauerwerk, poröse Oberfläche'), [0.05,0.05,0.07,0.09,0.10,0.12], S, ''),
                    ('PTB', P(49,'Karlen','Brickwall, stuccoed with a rough finish'), [0.03,0.03,0.03,0.04,0.05,0.07], S, '')],
 'Yeso sobre metal desplegado': [('PTB', P(320,'Beranek','Walls, 30 mm plaster on metal lath'), [0.14,0.10,0.06,0.05,0.04,0.03], S, ''),
                                 ('PTB', P(281,'Harris, Handbook of Acoustical Measurements','Plaster, gypsum or lime, rough finish on lath'), [0.14,0.10,0.06,0.05,0.04,0.03], S, ''),
                                 ('PTB', P(350,'Davis, Sound System Engineering','Plaster, gypsum or lime, rough finish on lath'), [0.02,0.03,0.04,0.05,0.04,0.03], S, 'Discrepa de Harris en graves')],
 'Ladrillo visto pintado': [('PTB', P(6,'Harris','Brick, unglazed, painted'), [0.01,0.01,0.02,0.02,0.02,0.03], S, '')],
 'Ladrillo visto sin pintar': [('PTB', P(5,'Harris','Brick, unglazed'), [0.03,0.03,0.03,0.04,0.05,0.07], S, ''),
                               ('PTB', P(34,'Bobran, Handbuch der Bauphysik','Smooth brickwork with flush pointing'), [0.02,0.03,0.03,0.04,0.05,0.07], S, '')],
 'Hormigón pintado': [('PTB', P(31,'Bobran','Smooth concrete, painted or glazed'), [0.01,0.01,0.01,0.02,0.02,0.02], N, 'Fuente primaria del dato DK')],
 'Hormigón sin pintar': [('PTB', P(30,'Bobran','Smooth unpainted concrete'), [0.01,0.01,0.02,0.02,0.02,0.05], N, 'Fuente primaria del dato V08/DK')],
 'Hormigón normal': [('PTB', P(30,'Bobran','Smooth unpainted concrete'), [0.01,0.01,0.02,0.02,0.02,0.05], N, 'Fuente primaria del dato V08/DK')],
 'Hormigón rústico': [('PTB', P(29,'Bobran','Rough concrete'), [0.02,0.03,0.03,0.03,0.04,0.07], N, 'Fuente primaria del dato V08/DK')],
 'Hormigón rasado o monolítico': [('PTB', P(54,'Beranek','Floors, concrete floor'), [0.01,0.01,0.02,0.02,0.02,0.02], N, 'Referencia; Carrión da un valor algo mayor')],
 'Cielorraso de placas de yeso 13 mm + espacio aire': [('PTB', P(341,'Fasold y Winkler','Plasterboard on frame, 13 mm boards, 100 mm empty cavity'), [0.08,0.11,0.05,0.03,0.02,0.03], S, '')],
 'Placa de yeso 12 mm sobre perfiles, cámara 10 cm': [('PTB', P(275,'C. M. Harris, Noise Control in Buildings','Gypsum board 12,7 mm nailed to studs'), [0.29,0.10,0.05,0.04,0.07,0.09], N, 'Fuente primaria del dato DK/FADU')],
 'Cielo raso de placas de fibra mineral': [('PTB', P(2523,'C. M. Harris','Fissured ceiling tile'), [0.49,0.53,0.53,0.75,0.92,0.99], N, 'Fuente primaria del dato V08')],
 'Baldosa cerámica': [('PTB', P(14,'J. Meyer','Glatter Steinfußboden, Fliesen'), [0.01,0.01,0.02,0.02,0.03,0.03], S, ''),
                      ('PTB', P(65,'Karlen','Floors, tiles on concrete'), [0.02,0.02,0.02,0.02,0.03,0.03], S, '')],
 'Mármol o azulejo': [('PTB', P(10,'Harris','Marble or glazed tile'), [0.01,0.01,0.01,0.01,0.02,0.02], S, '')],
 'Parquet': [('PTB', P(414,'Beranek','Floors, wood parquet on concrete'), [0.04,0.04,0.07,0.06,0.06,0.07], S, '')],
 'Parquet sobre asfalto': [('PTB', P(353,'Harris','Floors, wood parquet in asphalt on concrete'), [0.04,0.04,0.07,0.06,0.06,0.07], S, ''),
                           ('PTB', P(394,'Ingerslev','Parquet fixed in asphalt, on concrete'), [0.04,0.04,0.07,0.06,0.06,0.07], S, '')],
 'Alfombra de goma 0,5 cm': [('PTB', P(167,'Karlen','Floors, 5 mm rubber carpet on concrete'), [0.04,0.04,0.08,0.12,0.10,0.10], N, 'Confirma 0,10 en 2000 Hz')],
 'Alfombra de lana 1,2 kg/m²': [('PTB', P(119,'C. M. Harris','Carpet: woven wool loop 1,2 kg/m², no pad'), [0.10,0.16,0.11,0.30,0.50,0.47], N, 'Fuente primaria (coincide exactamente)')],
 'Alfombra de lana 2,3 kg/m²': [('PTB', P(121,'C. M. Harris','Carpet: woven wool loop 2,3 kg/m², no pad'), [0.17,0.18,0.21,0.50,0.63,0.83], N, 'Fuente primaria (coincide exactamente)')],
 'Cortina 338 g/m²': [('PTB', P(130,'C. M. Harris','Drapes: light velour 338 g/m², hung straight'), [0.03,0.04,0.11,0.17,0.24,0.35], N, 'Fuente primaria (coincide exactamente)')],
 'Cortina 475 g/m² fruncida al 50%': [('PTB', P(131,'C. M. Harris','Drapes: medium velour 475 g/m², draped to half area'), [0.07,0.31,0.49,0.75,0.70,0.60], N, 'Fuente primaria (coincide exactamente)')],
 'Espuma acústica de poliuretano tipo B 50 mm': [('PTB', P(767,'Davis, Sound System Engineering','Foam, Sonex, 2-in thick'), [0.08,0.25,0.61,0.92,0.95,0.92], S, '')],
 'Espuma acústica de poliuretano tipo B 75 mm': [('PTB', P(768,'Davis, Sound System Engineering','Foam, Sonex, 3-in thick'), [0.14,0.43,0.98,1.03,1.00,1.00], S, '')],
 'Lana de vidrio 48 kg/m³ 25 mm': [('PTB', P(221,'Harris','Fiberglass boards, 25,4 mm, 24–48 kg/m³'), [0.08,0.25,0.65,0.85,0.80,0.75], S, '')],
 'Lana de vidrio 48 kg/m³ 50 mm': [('PTB', P(222,'Harris','Fiberglass boards, 51 mm, 24–48 kg/m³'), [0.17,0.55,0.80,0.90,0.85,0.80], S, '')],
 'Puerta de madera maciza': [('PTB', P(396,'Bobran','Solid wooden door'), [0.14,0.10,0.06,0.08,0.10,0.10], N, 'Fuente primaria del dato V08')],
 'Pupitre de concha plástica': [('PTB', P(497,'RAMSETE','Unoccupied plastic chairs (α × 0,5 m²)'), [0.03,0.05,0.05,0.10,0.15,0.10], N, 'Fuente primaria del dato V08'),
                                ('PTB', P(465,'J. Meyer','Holzstühle ohne Polster (α × 0,5 m²)'), [0.025,0.04,0.05,0.06,0.06,0.06], N, 'Fuente primaria del dato V08')],
 'Persona sentada (estudiante) con su silla': [('PTB', P(476,'Kuttruff; Meyer, Kunstmann y Kuttruff','Seated audience on wooden chairs, ca. 1 pers/m²'), [0.16,0.24,0.56,0.69,0.81,0.78], N, 'Fuente primaria del dato V08'),
                                               ('PTB', 'PTB hoja abs_areas — Einzelperson, sitzend, männlich im Anzug [DNA-Tabelle 1968] (sin silla; 125 Hz no dado)', [0.23,0.23,0.56,0.78,0.88,0.89], N, 'Referencia: persona sola; 125 Hz copiado de 250 Hz solo para mostrar')],
}
VIDRIO_PTB = [
 ('PTB', P(193,'Harris','Glass, ordinary window glass'), [0.35,0.25,0.18,0.12,0.07,0.04], S, ''),
 ('PTB', P(197,'J. Meyer','Einfachverglasung (vidrio sencillo)'), [0.25,0.15,0.10,0.05,0.03,0.03], S, ''),
 ('PTB', P(201,'Lawrence, Architectural Acoustics','Windows'), [0.32,0.10,0.08,0.06,0.04,0.02], S, ''),
 ('PTB', P(207,'Fasold y Winkler','Single pane of glass, 3 mm'), [0.08,0.04,0.03,0.03,0.02,0.02], S, ''),
]
for k, m in enumerate(MAT):
    if m[0] in PTB_ADD:
        m[6].extend(PTB_ADD[m[0]])
    if m[0] == 'Vidrio':
        vals = [(f, n, v, S, '' if f != 'FADU' else 'Espectro sin respaldo') if f in ('V08', 'DK') else (f, n, v, e, nt) for (f, n, v, e, nt) in m[6]]
        vals = [x for x in vals if not (x[0] == 'DK' and '6mm' in x[1])] + [('DK','4mm glass',[0.30,0.20,0.10,0.07,0.05,0.02],S,'')]
        MAT[k] = (m[0], m[1], m[2], m[3], m[4], 'Actualizar (mediana de 6 fuentes de vidrio sencillo; reemplaza la elección anterior)', vals + VIDRIO_PTB)
    if m[0] == 'Yeso sobre metal desplegado':
        MAT[k] = m[:5] + ('Actualizar (mediana; Harris y Beranek dan más absorción en graves)', m[6])
    if m[0] in ('Espuma acústica de poliuretano tipo B 50 mm', 'Espuma acústica de poliuretano tipo B 75 mm'):
        MAT[k] = m[:5] + ('Actualizar (mediana con PTB); sin marca', m[6])
    if m[0] in ('Revoque rugoso', 'Ladrillo visto sin pintar', 'Baldosa cerámica', 'Parquet sobre asfalto'):
        MAT[k] = MAT[k][:5] + ('Actualizar (mediana con PTB)' if m[1] != '(nuevo)' else 'Agregar', MAT[k][6])
MAT.append(('Puerta metálica', '(nuevo)', 'Aberturas', 'Puerta de lámina metálica', 'α por m²', 'Agregar', [
   ('PTB', P(583,'RAMSETE','Iron door'), [0.01,0.01,0.02,0.02,0.03,0.03], S, 'Fuente única')]))

wb = Workbook()
ws = wb.active; ws.title = 'Leeme'
txt = [('Base de materiales propuesta v3 — Room Acoustic (base completa para el software)', B), ('Fecha: 2026-12-24. Estado: propuesta final para aprobación; el software NO usa todavía estos valores.', AR),
 ('Contenido: los 39 materiales actuales (revisados) más los materiales nuevos que faltaban para describir las aulas reales y para el módulo 1.', AR), ('', AR),
 ('Hojas:', B), ('• Fuentes: catálogo de fuentes con cita y enlace.', AR),
 ('• Valores_por_fuente: cada valor encontrado, con la fuente, el nombre original y si entra en la mediana.', AR),
 ('• Propuesta: valor propuesto por material = MEDIANA, banda por banda, de las filas marcadas «Sí» (fórmulas).', AR), ('', AR),
 ('Criterio:', B), ('1. El material se describe por lo que se ve en las aulas (fotos del Anexo 5 del estudio de 2020).', AR),
 ('2. Se buscan varias fuentes publicadas; la mediana reduce el peso de un valor extremo.', AR),
 ('3. Los duplicados exactos de otra fuente se marcan «No» para no contarlos dos veces.', AR),
 ('4. Vidrio, ventana abierta y mesa del docente se fijan por decisión del equipo (2026-12-24).', AR),
 ('5. Unidad: «α por m²» se multiplica por el área; «m² por unidad» se multiplica por la cantidad de objetos o personas.', AR),
 ('6. Valores mayores que 1 (efecto de borde en ensayos): se conservan tal cual en Valores_por_fuente y la hoja Propuesta los limita a 1,00 (decisión del equipo, 2026-12-24).', AR),
 ('7. NTC 4595:2025 (numeral 8.4.8) exige el TR a media ocupación: usar «Persona sentada (estudiante) con su silla» para los puestos ocupados.', AR),
 ('8. Celdas amarillas en Valores_por_fuente: columna «Entra en la mediana»; se puede cambiar y la propuesta se recalcula.', AR), ('', AR),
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
for mat, sw, cat, desc, unit, accion, vals in MAT:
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
hp = ['Material propuesto', 'Nombre actual en el software', 'Descripción', 'Unidad', '125 Hz', '250 Hz', '500 Hz', '1000 Hz', '2000 Hz', '4000 Hz', 'Fuentes que entran', 'Criterio', 'Categoría', 'Acción recomendada']
for j, h in enumerate(hp, 1):
    c = wp.cell(row=1, column=j, value=h); c.font = HF; c.fill = H; c.border = BD; c.alignment = Alignment(wrap_text=True)
FIJOS = {'Ventana abierta', 'Madera compensada sin cámara'}
for i, (mat, sw, cat, desc, unit, accion, vals) in enumerate(MAT, 2):
    a, b = rows[mat]
    for j, v in enumerate([mat, sw, desc, unit], 1):
        c = wp.cell(row=i, column=j, value=v); c.font = AR; c.border = BD; c.alignment = Alignment(wrap_text=True, vertical='top')
    for k in range(6):
        col = get_column_letter(5+k)
        if mat in FIJOS:
            f = f"=MIN(1,Valores_por_fuente!{col}{a})"
        else:
            aux = get_column_letter(13+k)
            f = f'=MIN(1,MEDIAN(Valores_por_fuente!{aux}{a}:{aux}{b}))'
        c = wp.cell(row=i, column=5+k, value=f); c.font = AR; c.border = BD; c.number_format = '0.000'
    c = wp.cell(row=i, column=11, value=f'=COUNTIF(Valores_por_fuente!$K${a}:$K${b},"Sí")'); c.font = AR; c.border = BD
    c = wp.cell(row=i, column=12, value='Valor fijado por decisión del equipo (2026-12-24)' if mat in FIJOS else 'Mediana por banda de las fuentes marcadas «Sí»'); c.font = AR; c.border = BD
    c = wp.cell(row=i, column=13, value=cat); c.font = AR; c.border = BD
    c = wp.cell(row=i, column=14, value=accion); c.font = AR; c.border = BD; c.alignment = Alignment(wrap_text=True, vertical='top')
for col, w in zip('ABCDEFGHIJKLMN', [40, 40, 60, 14, 9, 9, 9, 9, 9, 9, 10, 36, 22, 36]): wp.column_dimensions[col].width = w
wp.freeze_panes = 'E2'
wb.move_sheet('Propuesta', offset=-2)
wb.save(out)
