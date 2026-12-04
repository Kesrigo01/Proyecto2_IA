import unittest

from juego.dados import Dados
from juego.estado import PERSONA, PNJ, estado_inicial
from juego.final import utilidad


class TestUtilidad(unittest.TestCase):
    def test_gana_pierde_o_empata_desde_el_punto_de_vista_del_pnj(self):
        terminal = estado_inicial().con(turno=6)
        self.assertEqual(utilidad(terminal.con(puntos=(2, 3))), 1)
        self.assertEqual(utilidad(terminal.con(puntos=(3, 2))), -1)
        self.assertEqual(utilidad(terminal.con(puntos=(2, 2))), 0)

    def test_estado_no_terminal_lanza_value_error(self):
        with self.assertRaises(ValueError):
            utilidad(estado_inicial())

    def test_dados_con_misma_semilla_reproducen_la_secuencia(self):
        primero, segundo = Dados(17), Dados(17)
        secuencia = lambda dados: [(dados.d4(), dados.d6()) for _ in range(30)]
        self.assertEqual(secuencia(primero), secuencia(segundo))


if __name__ == "__main__":
    unittest.main()
