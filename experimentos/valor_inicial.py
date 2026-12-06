"""Experimento 1: valor inicial exacto para cada variante.

Uso: python3 -m experimentos.valor_inicial
"""

from ia.decision import decidir
from ia.minimax import Minimax
from juego.carnada import Carnada
from juego.juego import JuegoBase
from juego.mal_tiempo import MalTiempo


def calcular(juego):
    """Devuelve la decisión inicial y el valor exacto del estado inicial."""
    ia = Minimax(juego)
    estado = juego.inicial()
    decision = decidir(ia, estado)
    return decision, ia.valor(estado)


def imprimir(juego, decision, valor_inicial):
    """Imprime los resultados de un juego como tabla Markdown."""
    ventaja = (
        "persona" if valor_inicial < 0
        else "PNJ" if valor_inicial > 0
        else "ninguno"
    )
    print(f"\n## {juego.nombre}")
    print(f"Valor inicial: `{valor_inicial}` ({float(valor_inicial):.4f})")
    print(f"Ventaja: {ventaja}")
    print(f"Nodos: {decision.nodos} | Tiempo: {decision.tiempo:.6f} s")
    print("\n| Primera acción de la persona | Valor exacto | Decimal |")
    print("| --- | ---: | ---: |")
    for accion, valor in decision.valores.items():
        marca = " ✓" if accion == decision.elegida else ""
        print(f"| {accion}{marca} | `{valor}` | {float(valor):.4f} |")


def main():
    for juego in (JuegoBase(), MalTiempo(), Carnada()):
        decision, valor_inicial = calcular(juego)
        imprimir(juego, decision, valor_inicial)


if __name__ == "__main__":
    main()
