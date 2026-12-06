import unittest
from fractions import Fraction as F
from itertools import product

from ia.jugadores import JugadorAzar, JugadorMinimax, JugadorVoraz
from juego.acciones import Accion, Pesca
from juego.carnada import Carnada
from juego.dados import Dados
from juego.estado import estado_inicial
from juego.juego import JuegoBase
from juego.mal_tiempo import MalTiempo
from juego.mapa import Zona
from juego.partida import jugar


class DadosFijos:
    """Dados que sacan las caras indicadas, en orden."""

    def __init__(self, caras):
        self.caras = list(caras)

    def tirar(self, lados):
        return self.caras.pop(0) % lados + 1

    def d4(self):
        return self.tirar(4)

    def d6(self):
        return self.tirar(6)


class TestLanzar(unittest.TestCase):
    def test_los_dados_siguen_la_distribucion_de_minimax(self):
        for juego in (JuegoBase(), MalTiempo(), Carnada()):
            estado = juego.inicial().con(zonas=(Zona.ARRECIFE, Zona.BAHIA), puntos=(1, 1))
            for accion in juego.acciones(estado):
                obtenido = {}
                # 12 es múltiplo de 4 y de 6: cada cara sale la misma cantidad de veces.
                for caras in product(range(12), repeat=2):
                    nuevo, _ = juego.lanzar(estado, accion, DadosFijos(caras))
                    obtenido[nuevo] = obtenido.get(nuevo, 0) + F(1, 144)
                esperado = {e: p for p, e in juego.resultados(estado, accion)}
                self.assertEqual(obtenido, esperado, str(accion))


class TestJugadores(unittest.TestCase):
    def setUp(self):
        self.juego = JuegoBase()

    def test_minimax_juega_para_los_dos_lados(self):
        # Último turno del PNJ con empate, y el penúltimo para la persona.
        estado = estado_inicial().con(
            zonas=(Zona.BAHIA, Zona.MANGLAR), puntos=(2, 2),
            red_usada=(True, True), turno=5)
        jugador = JugadorMinimax(self.juego)
        self.assertEqual(jugador.elegir(estado), Accion(Zona.MANGLAR, Pesca.ANZUELO))
        anterior = estado.con(turno=4)
        valores = {a: jugador.ia.valor_accion(anterior, a)
                   for a in self.juego.acciones(anterior)}
        self.assertEqual(valores[jugador.elegir(anterior)], min(valores.values()))

    def test_voraz_busca_mas_puntos_esperados(self):
        # Desde el puerto: red en Bahía 3/2, anzuelo en Bahía 4/3, Manglar menos de 1.
        self.assertEqual(JugadorVoraz(self.juego).elegir(estado_inicial()),
                         Accion(Zona.BAHIA, Pesca.RED))

    def test_azar_elige_acciones_legales(self):
        estado = estado_inicial()
        jugador = JugadorAzar(self.juego, semilla=1)
        elegidas = {jugador.elegir(estado) for _ in range(200)}
        self.assertEqual(elegidas, set(self.juego.acciones(estado)))


class TestPartida(unittest.TestCase):
    def partida(self, juego):
        return jugar(juego, JugadorAzar(juego, 1), JugadorVoraz(juego), Dados(7))

    def test_seis_turnos_y_misma_semilla_misma_partida(self):
        for juego in (JuegoBase(), MalTiempo(), Carnada()):
            final, historial = self.partida(juego)
            self.assertTrue(juego.es_terminal(final))
            self.assertEqual(len(historial), 6)
            self.assertEqual((final, historial), self.partida(juego))


if __name__ == "__main__":
    unittest.main()
