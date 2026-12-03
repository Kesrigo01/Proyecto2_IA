"""Jugadores simulados. Todos eligen con elegir(estado) y sirven para los dos lados.

Si hay empate, se quedan con la primera acción en el orden de juego.acciones().
"""

import random

from .minimax import Minimax


class JugadorMinimax:
    """El PNJ busca el mayor valor y la persona el menor."""

    def __init__(self, juego):
        self.juego = juego
        self.ia = Minimax(juego)
        self.elegidas = {}

    def elegir(self, estado):
        if estado not in self.elegidas:
            mejor = max if self.juego.juega_max(estado) else min
            self.elegidas[estado] = mejor(
                self.juego.acciones(estado),
                key=lambda accion: self.ia.valor_accion(estado, accion))
        return self.elegidas[estado]


class JugadorVoraz:
    """Busca la mayor cantidad de puntos esperados en este turno."""

    def __init__(self, juego):
        self.juego = juego

    def puntos_esperados(self, estado, accion):
        j = estado.jugador
        return sum(p * (nuevo.puntos[j] - estado.puntos[j])
                   for p, nuevo in self.juego.resultados(estado, accion))

    def elegir(self, estado):
        return max(self.juego.acciones(estado),
                   key=lambda accion: self.puntos_esperados(estado, accion))


class JugadorAzar:
    def __init__(self, juego, semilla=None):
        self.juego = juego
        self.rng = random.Random(semilla)

    def elegir(self, estado):
        return self.rng.choice(self.juego.acciones(estado))
