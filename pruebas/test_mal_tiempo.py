import unittest
from fractions import Fraction as F

from juego.acciones import Accion, Pesca
from juego.estado import PERSONA, PNJ, estado_inicial
from juego.juego import JuegoBase
from juego.mal_tiempo import MalTiempo
from juego.mapa import Zona


class TestMalTiempo(unittest.TestCase):
    def setUp(self):
        self.juego = MalTiempo()
        self.estado = estado_inicial().con(zonas=(Zona.ARRECIFE, Zona.BAHIA), puntos=(5, 5))

    def finales(self, estado, accion):
        """(zona, puntos) de quien pescó, con su probabilidad."""
        return {(e.zonas[PERSONA], e.puntos[PERSONA]): p
                for p, e in self.juego.resultados(estado, accion)}

    def test_anzuelo_en_arrecife(self):
        self.assertEqual(self.finales(self.estado, Accion(Zona.ARRECIFE, Pesca.ANZUELO)), {
            (Zona.ARRECIFE, 5): F(3, 8), (Zona.PUERTO, 4): F(1, 8),
            (Zona.ARRECIFE, 8): F(3, 8), (Zona.PUERTO, 7): F(1, 8)})

    def test_el_puntaje_no_baja_de_cero(self):
        estado = self.estado.con(puntos=(0, 5))
        finales = self.finales(estado, Accion(Zona.ARRECIFE, Pesca.ANZUELO))
        self.assertEqual(finales[(Zona.PUERTO, 0)], F(1, 8))
        self.assertEqual(finales[(Zona.PUERTO, 2)], F(1, 8))

    def test_la_tormenta_solo_afecta_a_quien_pesco(self):
        accion = Accion(Zona.MAR_ABIERTO, Pesca.RED)
        lista = self.juego.resultados(self.estado, accion)
        self.assertEqual(sum(p for p, e in lista if e.zonas[PERSONA] == Zona.PUERTO), F(1, 4))
        for _, e in lista:
            self.assertEqual((e.zonas[PNJ], e.puntos[PNJ]), (Zona.BAHIA, 5))

    def test_los_peces_capturados_no_vuelven(self):
        lista = self.juego.resultados(self.estado, Accion(Zona.ARRECIFE, Pesca.ANZUELO))
        con_captura = [e for _, e in lista if e.puntos[PERSONA] == 7]
        self.assertEqual([e.peces[Zona.ARRECIFE] for e in con_captura], [3])

    def test_sin_tormenta_en_otras_zonas_o_sin_pescar(self):
        vacio = self.estado.con(peces=(0, 3, 3, 0, 1))
        casos = [(self.estado, Accion(Zona.BAHIA, Pesca.ANZUELO)),
                 (vacio, Accion(Zona.ARRECIFE, Pesca.NINGUNA))]
        for estado, accion in casos:
            self.assertEqual(self.juego.resultados(estado, accion),
                             JuegoBase().resultados(estado, accion))


if __name__ == "__main__":
    unittest.main()
