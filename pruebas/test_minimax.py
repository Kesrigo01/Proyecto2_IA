import unittest
from fractions import Fraction as F

from ia.minimax import Minimax
from juego.estado import estado_inicial
from juego.carnada import Carnada
from juego.juego import Juego, JuegoBase
from juego.mal_tiempo import MalTiempo
from juego.mapa import Zona


class JuegoMoneda(Juego):
    """Juego mínimo: MAX o MIN elige entre lo seguro (0) y una apuesta."""

    def __init__(self, max_empieza):
        self.max_empieza = max_empieza

    def inicial(self):
        return "inicio"

    def es_terminal(self, estado):
        return estado != "inicio"

    def utilidad(self, estado):
        return estado

    def juega_max(self, estado):
        return self.max_empieza

    def acciones(self, estado):
        return ["seguro", "apuesta"]

    def resultados(self, estado, accion):
        if accion == "seguro":
            return [(F(1), 0)]
        return [(F(3, 4), 1), (F(1, 4), -1)]


class TestMinimax(unittest.TestCase):
    def test_azar_es_la_suma_ponderada(self):
        self.assertEqual(Minimax(JuegoMoneda(True)).valor_accion("inicio", "apuesta"), F(1, 2))

    def test_max_toma_el_mayor(self):
        self.assertEqual(Minimax(JuegoMoneda(True)).valor("inicio"), F(1, 2))

    def test_min_toma_el_menor(self):
        self.assertEqual(Minimax(JuegoMoneda(False)).valor("inicio"), 0)

    def test_ejemplo_del_enunciado(self):
        # Último turno, empate 2-2 y el PNJ en el Manglar: la mejor opción es quedarse.
        juego = JuegoBase()
        ia = Minimax(juego)
        estado = estado_inicial().con(
            zonas=(Zona.BAHIA, Zona.MANGLAR), puntos=(2, 2),
            red_usada=(True, True), turno=5)
        self.assertEqual(ia.valor(estado), F(5, 6))
        mejor = max(juego.acciones(estado), key=lambda a: ia.valor_accion(estado, a))
        self.assertEqual(mejor.destino, Zona.MANGLAR)


class TestCache(unittest.TestCase):
    def test_mismo_valor_con_menos_nodos(self):
        for juego in (JuegoBase(), MalTiempo(), Carnada()):
            estado = juego.inicial().con(zonas=(Zona.BAHIA, Zona.ARRECIFE), turno=3)
            con, sin = Minimax(juego), Minimax(juego, usar_cache=False)
            for accion in juego.acciones(estado):
                self.assertEqual(con.valor_accion(estado, accion),
                                 sin.valor_accion(estado, accion))
            self.assertLess(con.nodos, sin.nodos)


if __name__ == "__main__":
    unittest.main()
