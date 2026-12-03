"""Partida completa entre dos jugadores."""

from .estado import PERSONA


def jugar(juego, persona, pnj, dados):
    """Devuelve el estado final y el historial de (estado, acción)."""
    estado = juego.inicial()
    historial = []
    while not juego.es_terminal(estado):
        jugador = persona if estado.jugador == PERSONA else pnj
        accion = jugador.elegir(estado)
        historial.append((estado, accion))
        estado, _ = juego.lanzar(estado, accion, dados)
    return estado, historial
