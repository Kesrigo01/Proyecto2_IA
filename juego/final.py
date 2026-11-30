"""Fin de partida y utilidad (sección 2.4 y 4)."""

from .estado import PERSONA, PNJ, Estado


def utilidad(estado: Estado):
    """Utilidad desde el punto de vista del PNJ: +1 gana, -1 pierde, 0 empata.

    Solo está definida cuando la partida terminó (6 turnos jugados).
    """
    if not estado.es_terminal:
        raise ValueError("La utilidad solo se define en estados terminales")
    diferencia = estado.puntos[PNJ] - estado.puntos[PERSONA]
    return (diferencia > 0) - (diferencia < 0)
