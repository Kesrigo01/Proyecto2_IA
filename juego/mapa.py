"""Mapa del juego: zonas, vecindad y datos fijos de cada zona (sección 2.1)."""

from enum import IntEnum


class Zona(IntEnum):
    PUERTO = 0
    MANGLAR = 1
    BAHIA = 2
    ARRECIFE = 3
    MAR_ABIERTO = 4


# Aristas del grafo (no dirigidas).
_ARISTAS = (
    (Zona.PUERTO, Zona.MANGLAR),
    (Zona.PUERTO, Zona.BAHIA),
    (Zona.MANGLAR, Zona.ARRECIFE),
    (Zona.BAHIA, Zona.ARRECIFE),
    (Zona.ARRECIFE, Zona.MAR_ABIERTO),
)

VECINOS = {
    z: tuple(sorted({b if a == z else a for a, b in _ARISTAS if z in (a, b)}))
    for z in Zona
}

# Indexados por Zona. El puerto no tiene peces.
PUNTOS_POR_PEZ = (0, 1, 2, 3, 4)
PECES_INICIALES = (0, 3, 3, 4, 1)


def destinos(zona):
    """Zonas a las que se puede llegar en un turno: quedarse o ir a una vecina."""
    return (zona,) + VECINOS[zona]
