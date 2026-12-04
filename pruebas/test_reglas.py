import unittest

from juego.acciones import Accion, Pesca, acciones_legales
from juego.estado import PERSONA, PNJ, estado_inicial
from juego.mapa import VECINOS, Zona


class TestReglas(unittest.TestCase):
    def test_grafo_exacto_y_simetrico(self):
        esperado = {
            Zona.PUERTO: (Zona.MANGLAR, Zona.BAHIA),
            Zona.MANGLAR: (Zona.PUERTO, Zona.ARRECIFE),
            Zona.BAHIA: (Zona.PUERTO, Zona.ARRECIFE),
            Zona.ARRECIFE: (Zona.MANGLAR, Zona.BAHIA, Zona.MAR_ABIERTO),
            Zona.MAR_ABIERTO: (Zona.ARRECIFE,),
        }
        self.assertEqual(VECINOS, esperado)
        for zona, vecinos in VECINOS.items():
            for vecino in vecinos:
                self.assertIn(zona, VECINOS[vecino])

    def test_acciones_desde_el_puerto_en_orden_fijo(self):
        self.assertEqual(acciones_legales(estado_inicial()), [
            Accion(Zona.PUERTO, Pesca.NINGUNA),
            Accion(Zona.MANGLAR, Pesca.ANZUELO),
            Accion(Zona.MANGLAR, Pesca.RED),
            Accion(Zona.BAHIA, Pesca.ANZUELO),
            Accion(Zona.BAHIA, Pesca.RED),
        ])

    def test_puerto_o_zona_sin_peces_solo_permite_no_pescar(self):
        estado = estado_inicial().con(zonas=(Zona.PUERTO, Zona.PUERTO),
                                      peces=(0, 0, 0, 0, 0))
        self.assertEqual(acciones_legales(estado), [
            Accion(Zona.PUERTO, Pesca.NINGUNA),
            Accion(Zona.MANGLAR, Pesca.NINGUNA),
            Accion(Zona.BAHIA, Pesca.NINGUNA),
        ])

    def test_con_peces_nunca_se_genera_no_pescar(self):
        estado = estado_inicial().con(zonas=(Zona.PUERTO, Zona.PUERTO))
        for accion in acciones_legales(estado):
            if accion.destino != Zona.PUERTO:
                self.assertNotEqual(accion.pesca, Pesca.NINGUNA)

    def test_red_usada_se_aplica_por_jugador(self):
        estado = estado_inicial().con(red_usada=(True, False))
        self.assertNotIn(Pesca.RED, {a.pesca for a in acciones_legales(estado)})
        estado_pnj = estado.con(turno=1)
        self.assertIn(Pesca.RED, {a.pesca for a in acciones_legales(estado_pnj)})

    def test_terminal_no_tiene_acciones(self):
        self.assertEqual(acciones_legales(estado_inicial().con(turno=6)), [])

    def test_estado_es_inmutable_y_hasheable(self):
        estado = estado_inicial()
        self.assertIsInstance(hash(estado), int)
        with self.assertRaises((AttributeError, TypeError)):
            estado.turno = 1

    def test_turnos_alternados_empezando_la_persona(self):
        estado = estado_inicial()
        self.assertEqual(estado.jugador, PERSONA)
        self.assertEqual(estado.con(turno=1).jugador, PNJ)
        self.assertEqual([estado.con(turno=i).jugador for i in range(6)],
                         [PERSONA, PNJ, PERSONA, PNJ, PERSONA, PNJ])


if __name__ == "__main__":
    unittest.main()
