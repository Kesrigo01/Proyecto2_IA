"""Variante B: mal tiempo.

Después de pescar en Arrecife o Mar abierto se lanza un d4. Con 1 hay tormenta:
quien pescó pierde 1 punto (mínimo 0) y vuelve al puerto.
"""

from fractions import Fraction

from .acciones import Pesca
from .juego import JuegoBase
from .mapa import Zona
from .pesca import cambiar

ZONAS_CON_TORMENTA = (Zona.ARRECIFE, Zona.MAR_ABIERTO)
P_TORMENTA = Fraction(1, 4)


def hay_riesgo(accion):
    return accion.pesca != Pesca.NINGUNA and accion.destino in ZONAS_CON_TORMENTA


def tormenta(estado, j):
    """Estado después de que la tormenta golpea al jugador j."""
    return estado.con(
        zonas=cambiar(estado.zonas, j, Zona.PUERTO),
        puntos=cambiar(estado.puntos, j, max(estado.puntos[j] - 1, 0)),
    )


class MalTiempo(JuegoBase):
    nombre = "Mal tiempo"

    def resultados(self, estado, accion):
        normales = super().resultados(estado, accion)
        if not hay_riesgo(accion):
            return normales
        lista = []
        for p, nuevo in normales:
            lista.append((p * (1 - P_TORMENTA), nuevo))
            lista.append((p * P_TORMENTA, tormenta(nuevo, estado.jugador)))
        return lista

    def lanzar(self, estado, accion, dados):
        nuevo, texto = super().lanzar(estado, accion, dados)
        if not hay_riesgo(accion):
            return nuevo, texto
        cara = dados.d4()
        if cara == 1:
            return tormenta(nuevo, estado.jugador), f"{texto}; clima d4 = 1, tormenta"
        return nuevo, f"{texto}; clima d4 = {cara}, sin tormenta"
