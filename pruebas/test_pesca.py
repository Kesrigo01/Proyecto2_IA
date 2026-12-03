import unittest
from fractions import Fraction as F

from juego.acciones import Accion, Pesca, acciones_legales
from juego.estado import PERSONA, PNJ, estado_inicial
from juego.mapa import Zona
from juego.pesca import resultados


def peces_capturados(estado, accion):
    """Probabilidad de cada cantidad de peces capturados."""
    zona = accion.destino
    return {estado.peces[zona] - nuevo.peces[zona]: p
            for p, nuevo in resultados(estado, accion)}


class TestAnzuelo(unittest.TestCase):
    def probar(self, zona_rival, esperado):
        for zona, p in esperado.items():
            rival = zona if zona_rival is None else zona_rival
            estado = estado_inicial().con(zonas=(zona, rival))
            obtenido = peces_capturados(estado, Accion(zona, Pesca.ANZUELO))
            self.assertEqual(obtenido.get(1, 0), p, zona.name)

    def test_probabilidad_por_zona(self):
        self.probar(Zona.PUERTO, {
            Zona.MANGLAR: F(5, 6), Zona.BAHIA: F(2, 3),
            Zona.ARRECIFE: F(1, 2), Zona.MAR_ABIERTO: F(1, 6)})

    def test_con_estorbo_pide_uno_mas(self):
        self.probar(None, {
            Zona.MANGLAR: F(2, 3), Zona.BAHIA: F(1, 2),
            Zona.ARRECIFE: F(1, 3), Zona.MAR_ABIERTO: 0})


class TestRed(unittest.TestCase):
    red = Accion(Zona.BAHIA, Pesca.RED)

    def test_normal(self):
        self.assertEqual(peces_capturados(estado_inicial(), self.red),
                         {0: F(1, 2), 1: F(1, 4), 2: F(1, 4)})

    def test_tope_en_los_peces_que_quedan(self):
        estado = estado_inicial().con(peces=(0, 3, 1, 4, 1))
        self.assertEqual(peces_capturados(estado, self.red),
                         {0: F(1, 2), 1: F(1, 2)})

    def test_con_estorbo_captura_uno_menos(self):
        estado = estado_inicial().con(zonas=(Zona.PUERTO, Zona.BAHIA))
        self.assertEqual(peces_capturados(estado, self.red),
                         {0: F(3, 4), 1: F(1, 4)})

    def test_se_gasta_aunque_no_capture(self):
        redes = {e.red_usada for _, e in resultados(estado_inicial(), self.red)}
        self.assertEqual(redes, {(True, False)})


class TestTurno(unittest.TestCase):
    def test_sin_pesca_solo_mueve_y_pasa_el_turno(self):
        estado = estado_inicial()
        accion = Accion(Zona.PUERTO, Pesca.NINGUNA)
        self.assertEqual(resultados(estado, accion), [(1, estado.con(turno=1))])

    def test_suma_los_puntos_a_quien_pesco(self):
        estado = estado_inicial().con(turno=1)
        nuevos = [e for _, e in resultados(estado, Accion(Zona.BAHIA, Pesca.ANZUELO))]
        self.assertEqual({e.puntos[PNJ] for e in nuevos}, {0, 2})
        for e in nuevos:
            self.assertEqual(e.puntos[PERSONA], 0)
            self.assertEqual(e.zonas, (Zona.PUERTO, Zona.BAHIA))

    def test_probabilidades_suman_uno_y_no_hay_estados_repetidos(self):
        for zona in Zona:
            for rival in Zona:
                estado = estado_inicial().con(zonas=(zona, rival))
                for accion in acciones_legales(estado):
                    lista = resultados(estado, accion)
                    self.assertEqual(sum(p for p, _ in lista), 1)
                    self.assertEqual(len({e for _, e in lista}), len(lista))


if __name__ == "__main__":
    unittest.main()
