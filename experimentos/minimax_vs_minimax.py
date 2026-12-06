"""Experimento 2: minimax contra minimax.

El promedio de los resultados debe acercarse al valor del estado inicial.

Uso: python3 -m experimentos.minimax_vs_minimax [partidas] [semilla]
"""

import sys
from math import sqrt

from ia.jugadores import JugadorMinimax
from juego.dados import Dados
from juego.carnada import Carnada
from juego.juego import JuegoBase
from juego.mal_tiempo import MalTiempo
from juego.partida import jugar


def simular(juego, partidas, semilla):
    """Juega las partidas y devuelve (jugador, lista de (final, historial))."""
    jugador = JugadorMinimax(juego)
    dados = Dados(semilla)
    return jugador, [jugar(juego, jugador, jugador, dados) for _ in range(partidas)]


def main():
    partidas = int(sys.argv[1]) if len(sys.argv) > 1 else 10_000
    semilla = int(sys.argv[2]) if len(sys.argv) > 2 else 2026
    print(f"Partidas: {partidas}, semilla: {semilla}")
    for juego in (JuegoBase(), MalTiempo(), Carnada()):
        jugador, jugadas = simular(juego, partidas, semilla)
        utilidades = [juego.utilidad(final) for final, _ in jugadas]
        promedio = sum(utilidades) / partidas
        teorico = float(jugador.ia.valor(juego.inicial()))
        # Error estándar del promedio: cuánto se espera que varíe por azar.
        error = sqrt(sum((u - promedio) ** 2 for u in utilidades) / partidas / partidas)
        print(f"\n{juego.nombre}")
        print(f"  PNJ gana {utilidades.count(1)}, empates {utilidades.count(0)}, "
              f"persona gana {utilidades.count(-1)}")
        print(f"  Promedio {promedio:.4f}, valor inicial {teorico:.4f}, "
              f"diferencia {promedio - teorico:+.4f} (error estándar {error:.4f})")


if __name__ == "__main__":
    main()
