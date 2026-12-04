"""Experimento 3: tres PNJ contra dos personas simuladas.

Uso: python3 -m experimentos.tres_pnj [partidas] [semilla]
"""

import sys
from collections import namedtuple

from ia.jugadores import JugadorAzar, JugadorMinimax, JugadorVoraz
from juego.carnada import Carnada
from juego.dados import Dados
from juego.estado import PERSONA, PNJ
from juego.juego import JuegoBase
from juego.mal_tiempo import MalTiempo
from juego.partida import jugar

Fila = namedtuple("Fila", "pnj persona victorias empates derrotas promedio "
                          "puntos_pnj puntos_persona")


def enfrentar(juego, partidas, semilla):
    """Una fila por combinación, siempre desde el punto de vista del PNJ."""
    minimax = JugadorMinimax(juego)
    filas = []
    for nombre_pnj in ("minimax", "voraz", "azar"):
        for nombre_persona in ("azar", "voraz"):
            # Cada generador tiene su propia semilla, fija para cada combinación.
            base = f"{semilla}-{nombre_pnj}-{nombre_persona}"

            def crear(nombre, lado):
                if nombre == "minimax":
                    return minimax
                if nombre == "voraz":
                    return JugadorVoraz(juego)
                return JugadorAzar(juego, f"{base}-{lado}")

            pnj, persona = crear(nombre_pnj, "pnj"), crear(nombre_persona, "persona")
            dados = Dados(f"{base}-dados")
            finales = [jugar(juego, persona, pnj, dados)[0] for _ in range(partidas)]
            utilidades = [juego.utilidad(f) for f in finales]
            filas.append(Fila(
                nombre_pnj, nombre_persona, utilidades.count(1),
                utilidades.count(0), utilidades.count(-1),
                sum(utilidades) / partidas,
                sum(f.puntos[PNJ] for f in finales) / partidas,
                sum(f.puntos[PERSONA] for f in finales) / partidas))
    return filas


def imprimir(juego, filas, partidas):
    print(f"\n## {juego.nombre}\n")
    print("| PNJ | Persona | Victorias | Empates | Derrotas | Promedio "
          "| Puntos PNJ | Puntos persona |")
    print("| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |")
    for f in filas:
        cuentas = " | ".join(f"{n} ({100 * n / partidas:.1f}%)"
                             for n in (f.victorias, f.empates, f.derrotas))
        print(f"| {f.pnj} | {f.persona} | {cuentas} | {f.promedio:+.3f} "
              f"| {f.puntos_pnj:.2f} | {f.puntos_persona:.2f} |")


def main():
    partidas = int(sys.argv[1]) if len(sys.argv) > 1 else 1_000
    semilla = int(sys.argv[2]) if len(sys.argv) > 2 else 2026
    print(f"Partidas por combinación: {partidas}, semilla: {semilla}")
    for juego in (JuegoBase(), MalTiempo(), Carnada()):
        imprimir(juego, enfrentar(juego, partidas, semilla), partidas)


if __name__ == "__main__":
    main()
