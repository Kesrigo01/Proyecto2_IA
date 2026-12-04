import unittest
from fractions import Fraction as F

from juego.acciones import Accion, Pesca, acciones_legales
from juego.carnada import Carnada
from juego.estado import estado_inicial
from juego.juego import JuegoBase
from juego.mapa import Zona
from juego.pesca import resultados


def probabilidad_captura(estado, accion):
    return sum(p for p, nuevo in resultados(estado, accion)
               if nuevo.peces[accion.destino] < estado.peces[accion.destino])


class TestCarnada(unittest.TestCase):
    def test_minimos_d6_en_las_16_combinaciones(self):
        # Cada tupla contiene: libre con carnada, libre sin carnada,
        # con estorbo y sin carnada, con estorbo y con carnada.
        esperado = {
            Zona.MANGLAR: (F(1), F(5, 6), F(2, 3), F(5, 6)),
            Zona.BAHIA: (F(5, 6), F(2, 3), F(1, 2), F(2, 3)),
            Zona.ARRECIFE: (F(2, 3), F(1, 2), F(1, 3), F(1, 2)),
            Zona.MAR_ABIERTO: (F(1, 3), F(1, 6), 0, F(1, 6)),
        }
        for zona, probabilidades in esperado.items():
            for estorbo, con_carnada, prob in zip(
                    (False, False, True, True), (True, False, False, True), probabilidades):
                estado = estado_inicial(carnadas=1).con(
                    zonas=(zona, zona if estorbo else Zona.PUERTO),
                    carnadas=(int(con_carnada), 1))
                pesca = Pesca.ANZUELO_CARNADA if con_carnada else Pesca.ANZUELO
                self.assertEqual(probabilidad_captura(estado, Accion(zona, pesca)), prob,
                                 (zona.name, estorbo, con_carnada))

    def test_carnada_se_gasta_aunque_falle(self):
        estado = estado_inicial(carnadas=1).con(peces=(0, 3, 3, 4, 1))
        accion = Accion(Zona.MAR_ABIERTO, Pesca.ANZUELO_CARNADA)
        fallo = [e for p, e in resultados(estado, accion)
                 if p and e.peces[Zona.MAR_ABIERTO] == estado.peces[Zona.MAR_ABIERTO]]
        self.assertTrue(fallo)
        self.assertEqual({e.carnadas for e in fallo}, {(0, 1)})

    def test_red_y_anzuelo_normal_no_gastan_carnada(self):
        estado = estado_inicial(carnadas=1)
        for pesca in (Pesca.RED, Pesca.ANZUELO):
            nuevos = [e for _, e in resultados(estado, Accion(Zona.BAHIA, pesca))]
            self.assertEqual({e.carnadas for e in nuevos}, {(1, 1)})

    def test_sin_carnada_no_se_genera_accion(self):
        estado = estado_inicial()
        self.assertNotIn(Pesca.ANZUELO_CARNADA,
                         {a.pesca for a in acciones_legales(estado)})

    def test_juego_base_no_genera_carnada(self):
        juego = JuegoBase()
        self.assertEqual(juego.inicial().carnadas, (0, 0))
        self.assertNotIn(Pesca.ANZUELO_CARNADA,
                         {a.pesca for a in juego.acciones(juego.inicial())})

    def test_juego_carnada_inicia_una_por_jugador(self):
        self.assertEqual(Carnada().inicial().carnadas, (1, 1))

    def test_probabilidades_suman_uno(self):
        estado = Carnada().inicial()
        for zona in Zona:
            estado_zona = estado.con(zonas=(Zona.PUERTO, zona))
            for accion in acciones_legales(estado_zona):
                self.assertEqual(sum(p for p, _ in resultados(estado_zona, accion)), F(1))


if __name__ == "__main__":
    unittest.main()
