"""Interfaz que usa la IA y reglas del juego base."""

from abc import ABC, abstractmethod

from .acciones import Pesca, acciones_legales
from .estado import PNJ, estado_inicial
from .final import utilidad
from .pesca import aplicar, peces_por_cara, resultados


class Juego(ABC):
    """Lo único que la IA necesita saber de un juego."""

    @abstractmethod
    def inicial(self):
        """Estado con el que empieza la partida."""

    @abstractmethod
    def es_terminal(self, estado):
        """True si la partida terminó."""

    @abstractmethod
    def utilidad(self, estado):
        """Valor de un estado terminal para MAX."""

    @abstractmethod
    def juega_max(self, estado):
        """True si le toca a MAX, False si le toca a MIN."""

    @abstractmethod
    def acciones(self, estado):
        """Acciones legales, siempre en el mismo orden."""

    @abstractmethod
    def resultados(self, estado, accion):
        """Lista de (probabilidad, estado resultante)."""


class JuegoBase(Juego):
    nombre = "Juego base"

    def inicial(self):
        return estado_inicial()

    def es_terminal(self, estado):
        return estado.es_terminal

    def utilidad(self, estado):
        return utilidad(estado)

    def juega_max(self, estado):
        return estado.jugador == PNJ

    def acciones(self, estado):
        return acciones_legales(estado)

    def resultados(self, estado, accion):
        return resultados(estado, accion)

    def lanzar(self, estado, accion, dados):
        """Juega la acción con dados reales. Devuelve el estado nuevo y qué pasó."""
        if accion.pesca == Pesca.NINGUNA:
            return aplicar(estado, accion, 0), "no pesca"
        caras = peces_por_cara(estado, accion)
        cara = dados.d6() if len(caras) == 6 else dados.d4()
        capturados = caras[cara - 1]
        return (aplicar(estado, accion, capturados),
                f"d{len(caras)} = {cara}, peces capturados: {capturados}")
