"""Estado del juego: estructura inmutable y hasheable."""

from dataclasses import dataclass, replace

from .mapa import PECES_INICIALES, Zona

PERSONA = 0  # juega primero (turnos pares); es el nodo MIN
PNJ = 1      # juega en turnos impares; es el nodo MAX
TURNOS_TOTALES = 6


@dataclass(frozen=True)
class Estado:
    """Todo lo necesario para continuar la partida desde este punto.

    Los campos por jugador son tuplas de 2 indexadas por PERSONA / PNJ.
    `peces` está indexado por Zona (el puerto siempre tiene 0).
    `turno` es el número de turnos ya jugados (0..6).
    `carnadas` queda en (0, 0) en el juego base; la variante A lo inicia en (1, 1).
    """

    zonas: tuple
    peces: tuple
    puntos: tuple
    red_usada: tuple
    turno: int
    carnadas: tuple = (0, 0)

    @property
    def jugador(self):
        """Jugador al que le toca mover."""
        return self.turno % 2

    @property
    def es_terminal(self):
        return self.turno >= TURNOS_TOTALES

    def con(self, **cambios):
        """Copia del estado con los campos indicados reemplazados."""
        return replace(self, **cambios)


def estado_inicial(carnadas=0):
    """Estado de inicio: ambas lanchas en el puerto, sin puntos y con la red disponible."""
    return Estado(
        zonas=(Zona.PUERTO, Zona.PUERTO),
        peces=PECES_INICIALES,
        puntos=(0, 0),
        red_usada=(False, False),
        turno=0,
        carnadas=(carnadas, carnadas),
    )
