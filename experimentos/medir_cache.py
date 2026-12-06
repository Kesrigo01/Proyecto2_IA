"""Nodos y tiempo del estado inicial con y sin caché.

Uso: python3 -m experimentos.medir_cache
"""

from time import perf_counter

from ia.minimax import Minimax
from juego.carnada import Carnada
from juego.juego import JuegoBase
from juego.mal_tiempo import MalTiempo


def main():
    for juego in (JuegoBase(), MalTiempo(), Carnada()):
        for usar_cache in (True, False):
            ia = Minimax(juego, usar_cache)
            inicio = perf_counter()
            valor = ia.valor(juego.inicial())
            tiempo = perf_counter() - inicio
            modo = "con caché" if usar_cache else "sin caché"
            print(f"{juego.nombre}, {modo}: valor {valor} ({float(valor):.4f}), "
                  f"{ia.nodos} nodos, {tiempo:.2f} s", flush=True)


if __name__ == "__main__":
    main()
