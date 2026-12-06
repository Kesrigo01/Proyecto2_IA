import unittest

from experimentos.comparar_variante import contar_carnada, contar_turnos, zona_por_turno
from experimentos.minimax_vs_minimax import simular
from juego.carnada import Carnada
from juego.estado import PERSONA, PNJ
from juego.juego import JuegoBase


class TestCompararVariante(unittest.TestCase):
    def test_cuenta_tres_turnos_por_jugador(self):
        _, jugadas = simular(JuegoBase(), 20, 7)
        for j in (PERSONA, PNJ):
            zonas, pescas = contar_turnos(jugadas, j)
            self.assertEqual(sum(zonas.values()), 60)
            self.assertEqual(sum(pescas.values()), 60)
            por_turno = zona_por_turno(jugadas, j)
            self.assertEqual([sum(c.values()) for c in por_turno.values()], [20, 20, 20])

    def test_carnada_se_usa_una_vez_como_maximo(self):
        _, jugadas = simular(Carnada(), 50, 7)
        for j in (PERSONA, PNJ):
            zonas, turnos, partidas = contar_carnada(jugadas, j)
            self.assertEqual(sum(zonas.values()), partidas)
            self.assertEqual(sum(turnos.values()), partidas)
            self.assertLessEqual(partidas, 50)

    def test_sin_carnada_no_se_cuenta(self):
        _, jugadas = simular(JuegoBase(), 20, 7)
        self.assertEqual(contar_carnada(jugadas, PNJ)[2], 0)


if __name__ == "__main__":
    unittest.main()
