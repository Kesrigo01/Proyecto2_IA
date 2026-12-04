import unittest
from fractions import Fraction as F

from ia.decision import Decision, decidir
from ia.minimax import Minimax
from juego.estado import estado_inicial
from juego.juego import Juego, JuegoBase
from juego.mapa import Zona
from pruebas.test_minimax import JuegoMoneda


class JuegoEmpate(Juego):
    """Todas las acciones valen lo mismo: gana la primera en el orden."""

    def inicial(self):
        return "inicio"

    def es_terminal(self, estado):
        return estado != "inicio"

    def utilidad(self, estado):
        return 0

    def juega_max(self, estado):
        return True

    def acciones(self, estado):
        return ["a", "b", "c"]

    def resultados(self, estado, accion):
        return [(F(1), accion)]


class TestDecision(unittest.TestCase):
    def test_max_elige_el_mayor(self):
        d = decidir(Minimax(JuegoMoneda(True)), "inicio")
        self.assertEqual(d.valores, {"seguro": 0, "apuesta": F(1, 2)})
        self.assertEqual(d.elegida, "apuesta")

    def test_min_elige_el_menor(self):
        d = decidir(Minimax(JuegoMoneda(False)), "inicio")
        self.assertEqual(d.elegida, "seguro")

    def test_desempate_primera_en_orden(self):
        d = decidir(Minimax(JuegoEmpate()), "inicio")
        self.assertEqual(d.elegida, "a")
        self.assertEqual(d.empatadas, ["a", "b", "c"])
        self.assertTrue(d.hubo_empate)
        self.assertFalse(decidir(Minimax(JuegoMoneda(True)), "inicio").hubo_empate)

    def test_nodos_y_tiempo_son_de_la_decision(self):
        ia = Minimax(JuegoBase())
        estado = estado_inicial().con(turno=4)
        d1 = decidir(ia, estado)
        self.assertGreater(d1.nodos, 0)
        self.assertGreaterEqual(d1.tiempo, 0)
        self.assertEqual(d1.nodos, ia.nodos)
        # con caché lleno, la segunda vez solo cuenta los nodos de azar
        d2 = decidir(ia, estado)
        self.assertEqual(ia.nodos, d1.nodos + d2.nodos)
        self.assertLess(d2.nodos, d1.nodos)

    def test_inmutable(self):
        d = decidir(Minimax(JuegoMoneda(True)), "inicio")
        with self.assertRaises(Exception):
            d.nodos = 0
        self.assertIsInstance(d, Decision)

    def test_ejemplo_del_enunciado(self):
        juego = JuegoBase()
        estado = estado_inicial().con(
            turno=5, puntos=(2, 2), zonas=(Zona.MAR_ABIERTO, Zona.MANGLAR),
            peces=(0, 1, 3, 4, 0), red_usada=(False, True))
        d = decidir(Minimax(juego), estado)
        self.assertEqual(list(d.valores), juego.acciones(estado))
        por_nombre = {str(a): v for a, v in d.valores.items()}
        self.assertEqual(por_nombre["MANGLAR + anzuelo"], F(5, 6))
        self.assertEqual(por_nombre["PUERTO + sin pesca"], 0)
        self.assertEqual(por_nombre["ARRECIFE + anzuelo"], F(1, 2))
        self.assertEqual(d.elegida.destino, Zona.MANGLAR)
        self.assertEqual(max(d.valores.values()), F(5, 6))


if __name__ == "__main__":
    unittest.main()
