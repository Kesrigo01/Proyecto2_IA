import unittest
from fractions import Fraction

from ia.minimax import Minimax
from juego.acciones import Accion, Pesca
from juego.estado import estado_inicial
from juego.juego import JuegoBase
from juego.mapa import Zona


class TestEjemploEnunciado(unittest.TestCase):
    def test_ejemplo_4_1(self):
        juego = JuegoBase()
        estado = estado_inicial().con(
            turno=5, puntos=(2, 2),
            zonas=(Zona.MAR_ABIERTO, Zona.MANGLAR),
            peces=(0, 1, 3, 4, 1), red_usada=(False, True))
        acciones = juego.acciones(estado)
        esperadas = [
            Accion(Zona.MANGLAR, Pesca.ANZUELO),
            Accion(Zona.PUERTO, Pesca.NINGUNA),
            Accion(Zona.ARRECIFE, Pesca.ANZUELO),
        ]
        self.assertEqual(acciones, esperadas)
        ia = Minimax(juego)
        valores = [ia.valor_accion(estado, accion) for accion in acciones]
        self.assertEqual(valores, [Fraction(5, 6), Fraction(0), Fraction(1, 2)])
        self.assertTrue(all(isinstance(valor, Fraction) for valor in valores))
        self.assertEqual(ia.valor(estado), Fraction(5, 6))
        mejor = max(acciones, key=lambda accion: ia.valor_accion(estado, accion))
        self.assertEqual(mejor.destino, Zona.MANGLAR)


if __name__ == "__main__":
    unittest.main()
