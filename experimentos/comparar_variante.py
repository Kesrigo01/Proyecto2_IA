"""Experimento 4: juego base contra la variante de mal tiempo.

Uso: python3 -m experimentos.comparar_variante [partidas] [semilla]
"""

import sys
from collections import Counter

from juego.acciones import Pesca
from juego.estado import PERSONA, PNJ
from juego.juego import JuegoBase
from juego.mal_tiempo import MalTiempo
from juego.mapa import Zona

from .minimax_vs_minimax import simular


def contar_turnos(jugadas, jugador):
    """Cuántos turnos terminó el jugador en cada zona y cuántos usó cada pesca."""
    zonas, pescas = Counter(), Counter()
    for _, historial in jugadas:
        for estado, accion in historial:
            if estado.jugador == jugador:
                zonas[accion.destino] += 1
                pescas[accion.pesca] += 1
    return zonas, pescas


def porcentajes(conteo, claves):
    total = sum(conteo.values())
    return ", ".join(f"{k.name} {100 * conteo[k] / total:.1f}%" for k in claves)


def main():
    partidas = int(sys.argv[1]) if len(sys.argv) > 1 else 10_000
    semilla = int(sys.argv[2]) if len(sys.argv) > 2 else 2026
    print(f"Partidas: {partidas}, semilla: {semilla}")
    for juego in (JuegoBase(), MalTiempo()):
        ia, jugadas = simular(juego, partidas, semilla)
        inicial = juego.inicial()
        print(f"\n{juego.nombre}")
        print(f"  Valor inicial: {float(ia.ia.valor(inicial)):.4f}")
        print(f"  Mejor primera jugada de la persona: {ia.elegir(inicial)}")
        for nombre, j in (("Persona", PERSONA), ("PNJ", PNJ)):
            zonas, pescas = contar_turnos(jugadas, j)
            print(f"  {nombre}, zonas elegidas: {porcentajes(zonas, Zona)}")
            print(f"  {nombre}, pesca: "
                  f"{porcentajes(pescas, (Pesca.NINGUNA, Pesca.ANZUELO, Pesca.RED))}")


if __name__ == "__main__":
    main()
