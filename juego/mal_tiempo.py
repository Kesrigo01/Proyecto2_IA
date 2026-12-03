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


class MalTiempo(JuegoBase):
    nombre = "Mal tiempo"

    def resultados(self, estado, accion):
        normales = super().resultados(estado, accion)
        if accion.pesca == Pesca.NINGUNA or accion.destino not in ZONAS_CON_TORMENTA:
            return normales
        j = estado.jugador
        lista = []
        for p, nuevo in normales:
            golpeado = nuevo.con(
                zonas=cambiar(nuevo.zonas, j, Zona.PUERTO),
                puntos=cambiar(nuevo.puntos, j, max(nuevo.puntos[j] - 1, 0)),
            )
            lista.append((p * (1 - P_TORMENTA), nuevo))
            lista.append((p * P_TORMENTA, golpeado))
        return lista
