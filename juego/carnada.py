"""Variante A: cada lancha empieza con una carnada para mejorar un anzuelo."""

from .estado import estado_inicial
from .juego import JuegoBase


class Carnada(JuegoBase):
    nombre = "Carnada"

    def inicial(self):
        return estado_inicial(carnadas=1)
