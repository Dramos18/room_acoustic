"""
Pruebas de Modelo/criteriosRT.py (decisión D-021).

Ejecutar desde la raíz del repositorio:
    python -m unittest tests.test_criterios_rt
"""
import unittest

from Modelo.criteriosRT import (
    tr_mid, limite_ntc4595, evaluar_criterios, texto_limite,
    ESTADO_DENTRO, ESTADO_FUERA, ESTADO_SIN_REQUISITO, ESTADO_NO_CALCULABLE,
)


def _rt(valor_mid, otros=1.0):
    return {125: otros, 250: otros, 500: valor_mid, 1000: valor_mid, 2000: valor_mid, 4000: otros}


class TestTrMid(unittest.TestCase):
    def test_promedio_bandas_medias(self):
        rt = {125: 9, 250: 9, 500: 0.6, 1000: 0.9, 2000: 0.9, 4000: 9}
        self.assertAlmostEqual(tr_mid(rt), 0.8)

    def test_valor_no_numerico(self):
        rt = _rt(0.5)
        rt[1000] = "Infinito"
        self.assertIsNone(tr_mid(rt))


class TestLimiteNTC(unittest.TestCase):
    def test_umbrales_tabla_21(self):
        self.assertEqual(limite_ntc4595(90.0), 0.6)
        self.assertEqual(limite_ntc4595(283.0), 0.6)      # límite inclusivo
        self.assertEqual(limite_ntc4595(283.01), 0.7)
        self.assertEqual(limite_ntc4595(566.0), 0.7)      # límite inclusivo
        self.assertIsNone(limite_ntc4595(566.01))         # sin requisito


class TestEvaluarCriterios(unittest.TestCase):
    def test_fuera_ntc_dentro_bb93(self):
        c = evaluar_criterios(_rt(0.75), _rt(0.70), 90.0)
        self.assertEqual(c["principal"], "ntc")
        self.assertEqual(c["ntc"]["estado"], ESTADO_FUERA)
        self.assertEqual(c["bb93"]["estado"], ESTADO_DENTRO)

    def test_ambos_modelos_deben_estar_dentro(self):
        # Sabine dentro, Eyring fuera -> fuera (regla heredada del criterio BB93)
        c = evaluar_criterios(_rt(0.55), _rt(0.65), 90.0)
        self.assertEqual(c["ntc"]["estado"], ESTADO_FUERA)

    def test_recinto_grande_usa_bb93(self):
        c = evaluar_criterios(_rt(0.9), _rt(0.85), 720.0)
        self.assertEqual(c["ntc"]["estado"], ESTADO_SIN_REQUISITO)
        self.assertEqual(c["principal"], "bb93")
        self.assertEqual(c["bb93"]["estado"], ESTADO_FUERA)

    def test_no_calculable(self):
        rt = _rt(0.5)
        rt[500] = "Infinito"
        c = evaluar_criterios(rt, _rt(0.5), 90.0)
        self.assertEqual(c["ntc"]["estado"], ESTADO_NO_CALCULABLE)

    def test_textos(self):
        c = evaluar_criterios(_rt(0.5), _rt(0.5), 400.0)
        self.assertEqual(texto_limite(c["ntc"]), "≤ 0,70 s")
        self.assertEqual(texto_limite(c["bb93"]), "≤ 0,80 s")


if __name__ == "__main__":
    unittest.main()
