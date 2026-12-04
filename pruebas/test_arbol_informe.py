"""El árbol calculado a mano en docs/informe_1.md coincide con minimax."""

import unittest
from fractions import Fraction as F

from ia.minimax import Minimax
from juego.estado import estado_inicial
from juego.juego import JuegoBase
from juego.mapa import Zona


class TestArbolInforme(unittest.TestCase):
    def test_dos_ultimos_turnos(self):
        juego = JuegoBase()
        ia = Minimax(juego)
        estado = estado_inicial().con(
            zonas=(Zona.ARRECIFE, Zona.ARRECIFE), peces=(0, 3, 1, 4, 1),
            puntos=(2, 2), red_usada=(True, False), turno=4)
        # (valor de la acción, valor sin pez, valor con pez)
        esperado = {
            Zona.ARRECIFE: (F(5, 9), F(5, 6), 0),
            Zona.MANGLAR: (F(7, 18), F(2, 3), F(1, 3)),
            Zona.BAHIA: (F(5, 18), F(5, 6), 0),
            Zona.MAR_ABIERTO: (F(11, 18), F(5, 6), F(-1, 2)),
        }
        acciones = juego.acciones(estado)
        self.assertEqual({a.destino for a in acciones}, set(esperado))
        for accion in acciones:
            valor, sin_pez, con_pez = esperado[accion.destino]
            self.assertEqual(ia.valor_accion(estado, accion), valor)
            hijos = [ia.valor(e) for _, e in juego.resultados(estado, accion)]
            self.assertEqual(hijos, [sin_pez, con_pez])
        self.assertEqual(ia.valor(estado), F(5, 18))


if __name__ == "__main__":
    unittest.main()
