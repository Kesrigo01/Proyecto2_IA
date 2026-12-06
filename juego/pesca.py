"""Resultado de una acción: navegar, pescar y pasar el turno."""

from fractions import Fraction

from .acciones import Pesca
from .mapa import PUNTOS_POR_PEZ

# Mínimo del d6 para capturar con anzuelo, indexado por Zona.
UMBRAL_ANZUELO = (None, 2, 3, 4, 6)


def cambiar(tupla, i, valor):
    """Copia de la tupla con la posición i cambiada."""
    return tupla[:i] + (valor,) + tupla[i + 1:]


def peces_por_cara(estado, accion):
    """Peces capturados con cada cara del dado. Sin pesca hay una sola cara."""
    if accion.pesca == Pesca.NINGUNA:
        return [0]
    zona = accion.destino
    estorbo = int(estado.zonas[1 - estado.jugador] == zona)
    if accion.pesca == Pesca.ANZUELO:
        umbral = UMBRAL_ANZUELO[zona] + estorbo
        return [int(cara >= umbral) for cara in range(1, 7)]
    if accion.pesca == Pesca.ANZUELO_CARNADA:
        umbral = UMBRAL_ANZUELO[zona] - 1 + estorbo
        return [int(cara >= umbral) for cara in range(1, 7)]
    if accion.pesca == Pesca.RED:
        # El estorbo se resta antes de aplicar el tope de peces que quedan.
        return [min(max(cara - 2 - estorbo, 0), estado.peces[zona])
                for cara in range(1, 5)]
    raise ValueError(f"Pesca sin implementar: {accion.pesca.value}")


def aplicar(estado, accion, capturados):
    """Estado que queda después de capturar esa cantidad de peces."""
    j = estado.jugador
    zona = accion.destino
    return estado.con(
        zonas=cambiar(estado.zonas, j, zona),
        peces=cambiar(estado.peces, zona, estado.peces[zona] - capturados),
        puntos=cambiar(estado.puntos, j,
                       estado.puntos[j] + capturados * PUNTOS_POR_PEZ[zona]),
        red_usada=cambiar(estado.red_usada, j,
                          estado.red_usada[j] or accion.pesca == Pesca.RED),
        carnadas=cambiar(estado.carnadas, j,
                         estado.carnadas[j] - (accion.pesca == Pesca.ANZUELO_CARNADA)),
        turno=estado.turno + 1,
    )


def resultados(estado, accion):
    """Lista de (probabilidad, estado resultante), sin estados repetidos."""
    caras = peces_por_cara(estado, accion)
    return [(Fraction(caras.count(n), len(caras)), aplicar(estado, accion, n))
            for n in sorted(set(caras))]
