"""Dados con semilla configurable, solo para jugar partidas.

El minimax no usa este módulo: sus nodos de azar usan probabilidades exactas.
"""

import random


class Dados:
    """Generador reproducible: la misma semilla produce la misma secuencia."""

    def __init__(self, semilla=None):
        self.semilla = semilla
        self._rng = random.Random(semilla)

    def d4(self):
        return self._rng.randint(1, 4)

    def d6(self):
        return self._rng.randint(1, 6)
