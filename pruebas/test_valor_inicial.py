"""Pruebas breves para el experimento del valor inicial."""

import unittest

from ia.decision import decidir
from ia.minimax import Minimax
from juego.juego import JuegoBase


class TestValorInicial(unittest.TestCase):
    def test_juego_base_valor_inicial_es_minimo_de_acciones(self):
        juego = JuegoBase()
        ia = Minimax(juego)
        estado = juego.inicial()
        decision = decidir(ia, estado)

        self.assertEqual(ia.valor(estado), min(decision.valores.values()))
        self.assertEqual(ia.valor(estado), decision.valores[decision.elegida])


if __name__ == "__main__":
    unittest.main()
