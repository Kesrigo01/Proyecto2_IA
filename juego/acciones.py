"""Acciones legales. Navegar + pescar es una sola decisión."""

from dataclasses import dataclass
from enum import Enum

from .estado import Estado
from .mapa import Zona, destinos


class Pesca(Enum):
    NINGUNA = "sin pesca"            # solo en el puerto o en zona sin peces
    ANZUELO = "anzuelo"
    ANZUELO_CARNADA = "anzuelo con carnada"
    RED = "red"


@dataclass(frozen=True)
class Accion:
    destino: Zona
    pesca: Pesca

    def __str__(self):
        return f"{self.destino.name} + {self.pesca.value}"


def acciones_legales(estado: Estado):
    """Lista de acciones legales del jugador al que le toca, en orden fijo.

    Orden: destinos (quedarse, luego vecinas por número de zona) y, para cada
    uno, anzuelo, anzuelo con carnada, red. Es vacía si la partida terminó.
    """
    if estado.es_terminal:
        return []
    j = estado.jugador
    resultado = []
    for destino in destinos(estado.zonas[j]):
        if destino == Zona.PUERTO or estado.peces[destino] == 0:
            resultado.append(Accion(destino, Pesca.NINGUNA))
            continue
        resultado.append(Accion(destino, Pesca.ANZUELO))
        if estado.carnadas[j] > 0:
            resultado.append(Accion(destino, Pesca.ANZUELO_CARNADA))
        if not estado.red_usada[j]:
            resultado.append(Accion(destino, Pesca.RED))
    return resultado
