"""
Criterios de referencia para el tiempo de reverberación medio (Tr MID).

Este módulo NO calcula el tiempo de reverberación: recibe los resultados de
Sabine y Eyring ya calculados por `Modelo/calculoRT2.py` y los compara contra
dos criterios de referencia (decisión D-021):

1. Criterio principal — NTC 4595:2025 (ICONTEC), Tabla 21, numeral 8.4.8:
   ambientes pedagógicos básicos,
     V <= 283 m³        -> TR máximo 0,6 s
     283 < V <= 566 m³  -> TR máximo 0,7 s
     V > 566 m³         -> sin requisito
   Frecuencias de referencia: 500, 1000 y 2000 Hz. Condición de la norma:
   media ocupación. Fuente citada por la norma: ANSI/ASA S12.60:2010, Parte 1.

2. Criterio de comparación — BB93 (Department for Education, Reino Unido,
   versión de febrero de 2015), Tabla 6: aula / sala de seminario,
   Tmf <= 0,8 s (edificación nueva). Condición: amoblado y desocupado.
   Se conserva por continuidad con el estudio de 2020 del Bloque H.

Ninguna de las dos normas aplica formalmente a la educación superior
(NTC 4595: preescolar, básica y media; BB93: colegios). Por eso el software
habla de "criterio de referencia" y de "dentro / fuera del criterio", nunca
de "cumplimiento normativo".

Regla de evaluación (la misma que usaba el software con BB93): el salón está
dentro del criterio solo si el Tr MID de Sabine y el de Eyring son ambos
menores o iguales al límite.
"""

BANDAS_TR_MID = (500, 1000, 2000)

# --- NTC 4595:2025, Tabla 21 ------------------------------------------------
NTC4595_NOMBRE = "NTC 4595:2025"
NTC4595_UMBRALES = ((283.0, 0.6), (566.0, 0.7))  # (volumen máximo m³, TR máximo s)
NTC4595_CONDICION = "media ocupación"

# --- BB93 (2015), Tabla 6 ---------------------------------------------------
BB93_NOMBRE = "BB93"
BB93_LIMITE = 0.8
BB93_CONDICION = "amoblado y desocupado"

ESTADO_DENTRO = "dentro"
ESTADO_FUERA = "fuera"
ESTADO_SIN_REQUISITO = "sin_requisito"
ESTADO_NO_CALCULABLE = "no_calculable"


def tr_mid(rt):
    """
    Promedio del RT60 en 500, 1000 y 2000 Hz.

    :param rt: dict {frecuencia: valor}. Un valor no numérico (p. ej. "Infinito")
               hace que el Tr MID no sea calculable.
    :return: float, o None si falta una banda o algún valor no es numérico.
    """
    if not rt:
        return None
    valores = []
    for f in BANDAS_TR_MID:
        v = rt.get(f)
        if not isinstance(v, (int, float)):
            return None
        valores.append(v)
    return sum(valores) / len(valores)


def limite_ntc4595(volumen):
    """TR máximo (s) de la NTC 4595:2025 según el volumen, o None si no hay requisito."""
    for volumen_max, limite in NTC4595_UMBRALES:
        if volumen <= volumen_max:
            return limite
    return None


def _estado(trmid_sabine, trmid_eyring, limite):
    if limite is None:
        return ESTADO_SIN_REQUISITO
    if trmid_sabine is None or trmid_eyring is None:
        return ESTADO_NO_CALCULABLE
    return ESTADO_DENTRO if (trmid_sabine <= limite and trmid_eyring <= limite) else ESTADO_FUERA


def evaluar_criterios(sabine, eyring, volumen):
    """
    Compara el Tr MID de Sabine y Eyring con los dos criterios de referencia.

    :param sabine: dict de RT60 por banda (Sabine).
    :param eyring: dict de RT60 por banda (Eyring).
    :param volumen: volumen del recinto en m³.
    :return: dict con:
        - 'tr_mid_sabine', 'tr_mid_eyring', 'volumen'
        - 'ntc':  {'nombre', 'limite', 'estado', 'condicion'}
        - 'bb93': {'nombre', 'limite', 'estado', 'condicion'}
        - 'principal': 'ntc', o 'bb93' cuando la NTC no fija requisito
          (V > 566 m³).
    """
    trs = tr_mid(sabine)
    tre = tr_mid(eyring)
    lim_ntc = limite_ntc4595(volumen)

    ntc = {
        "nombre": NTC4595_NOMBRE,
        "limite": lim_ntc,
        "estado": _estado(trs, tre, lim_ntc),
        "condicion": NTC4595_CONDICION,
    }
    bb93 = {
        "nombre": BB93_NOMBRE,
        "limite": BB93_LIMITE,
        "estado": _estado(trs, tre, BB93_LIMITE),
        "condicion": BB93_CONDICION,
    }
    return {
        "tr_mid_sabine": trs,
        "tr_mid_eyring": tre,
        "volumen": volumen,
        "ntc": ntc,
        "bb93": bb93,
        "principal": "ntc" if lim_ntc is not None else "bb93",
    }


def texto_limite(criterio):
    """'≤ 0,60 s' o 'Sin requisito' para mostrar en pantalla y en el PDF."""
    if criterio["limite"] is None:
        return "Sin requisito"
    return f"≤ {criterio['limite']:.2f} s".replace(".", ",")


def texto_estado(criterio, corto=False):
    """Texto del estado de un criterio (corto=True para la línea compacta de la pantalla)."""
    if corto:
        return {
            ESTADO_DENTRO: "Dentro",
            ESTADO_FUERA: "Fuera",
            ESTADO_SIN_REQUISITO: "Sin requisito",
            ESTADO_NO_CALCULABLE: "No calculable",
        }[criterio["estado"]]
    return {
        ESTADO_DENTRO: "Dentro del criterio",
        ESTADO_FUERA: "Fuera del criterio",
        ESTADO_SIN_REQUISITO: "Sin requisito para este volumen",
        ESTADO_NO_CALCULABLE: "No calculable",
    }[criterio["estado"]]


def evaluar_desde_resultados(resultados):
    """
    Devuelve resultados['criterios_rt'] o, si no existe (resultados creados por
    código anterior), lo calcula a partir de las dimensiones del salón.
    """
    criterios = resultados.get("criterios_rt")
    if criterios is not None:
        return criterios
    dim = (resultados.get("salon") or {}).get("dimensiones", {})
    try:
        volumen = float(dim.get("largo", 0)) * float(dim.get("ancho", 0)) * float(dim.get("altura", 0))
    except (TypeError, ValueError):
        volumen = 0.0
    return evaluar_criterios(resultados.get("sabine_rt") or {}, resultados.get("eyring_rt") or {}, volumen)
