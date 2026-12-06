"""Experimento 4: juego base contra las variantes de mal tiempo y carnada.

Uso: python3 -m experimentos.comparar_variante [partidas] [semilla]
"""

import sys
from collections import Counter

from juego.acciones import Pesca
from juego.carnada import Carnada
from juego.estado import PERSONA, PNJ
from juego.juego import JuegoBase
from juego.mal_tiempo import MalTiempo
from juego.mapa import Zona

from .minimax_vs_minimax import simular

ZONAS_DE_PESCA = (Zona.MANGLAR, Zona.BAHIA, Zona.ARRECIFE, Zona.MAR_ABIERTO)


def turno_propio(estado):
    """1, 2 o 3: cuántos turnos lleva el jugador, contando este."""
    return estado.turno // 2 + 1


def contar_turnos(jugadas, jugador):
    """Cuántos turnos terminó el jugador en cada zona y cuántos usó cada pesca."""
    zonas, pescas = Counter(), Counter()
    for _, historial in jugadas:
        for estado, accion in historial:
            if estado.jugador == jugador:
                zonas[accion.destino] += 1
                pescas[accion.pesca] += 1
    return zonas, pescas


def contar_carnada(jugadas, jugador):
    """Zonas y turnos en que el jugador gastó la carnada, y en cuántas partidas lo hizo."""
    zonas, turnos, partidas = Counter(), Counter(), 0
    for _, historial in jugadas:
        usada = False
        for estado, accion in historial:
            if estado.jugador == jugador and accion.pesca == Pesca.ANZUELO_CARNADA:
                zonas[accion.destino] += 1
                turnos[turno_propio(estado)] += 1
                usada = True
        partidas += usada
    return zonas, turnos, partidas


def zona_por_turno(jugadas, jugador):
    """Para cada turno propio, cuántas veces terminó en cada zona."""
    conteo = {t: Counter() for t in (1, 2, 3)}
    for _, historial in jugadas:
        for estado, accion in historial:
            if estado.jugador == jugador:
                conteo[turno_propio(estado)][accion.destino] += 1
    return conteo


def porcentajes(conteo, claves):
    total = sum(conteo.values()) or 1
    return ", ".join(f"{getattr(k, 'name', k)} {100 * conteo[k] / total:.1f}%"
                     for k in claves)


def resumen(juego, jugadas):
    utilidades = [juego.utilidad(final) for final, _ in jugadas]
    n = len(jugadas)
    puntos = [sum(final.puntos[j] for final, _ in jugadas) / n for j in (PERSONA, PNJ)]
    print(f"  PNJ gana {utilidades.count(1)}, empates {utilidades.count(0)}, "
          f"persona gana {utilidades.count(-1)}, promedio {sum(utilidades) / n:+.4f}")
    print(f"  Puntos promedio: persona {puntos[PERSONA]:.2f}, PNJ {puntos[PNJ]:.2f}")


def main():
    partidas = int(sys.argv[1]) if len(sys.argv) > 1 else 10_000
    semilla = int(sys.argv[2]) if len(sys.argv) > 2 else 2026
    print(f"Partidas: {partidas}, semilla: {semilla}")
    for juego in (JuegoBase(), MalTiempo(), Carnada()):
        ia, jugadas = simular(juego, partidas, semilla)
        inicial = juego.inicial()
        pescas_posibles = [Pesca.NINGUNA, Pesca.ANZUELO, Pesca.RED]
        if inicial.carnadas[PNJ]:
            pescas_posibles.insert(2, Pesca.ANZUELO_CARNADA)
        print(f"\n{juego.nombre}")
        print(f"  Valor inicial: {float(ia.ia.valor(inicial)):.4f}")
        print(f"  Mejor primera jugada de la persona: {ia.elegir(inicial)}")
        resumen(juego, jugadas)
        for nombre, j in (("Persona", PERSONA), ("PNJ", PNJ)):
            zonas, pescas = contar_turnos(jugadas, j)
            print(f"  {nombre}, zonas elegidas: {porcentajes(zonas, Zona)}")
            print(f"  {nombre}, pesca: {porcentajes(pescas, pescas_posibles)}")
        for turno, conteo in zona_por_turno(jugadas, PNJ).items():
            print(f"  PNJ, turno {turno}: {porcentajes(conteo, Zona)}")
        if inicial.carnadas[PNJ]:
            for nombre, j in (("Persona", PERSONA), ("PNJ", PNJ)):
                zonas, turnos, usadas = contar_carnada(jugadas, j)
                print(f"  {nombre} usa la carnada en {usadas} partidas "
                      f"({100 * usadas / partidas:.1f}%)")
                print(f"    por zona: {porcentajes(zonas, ZONAS_DE_PESCA)}")
                print(f"    por turno: {porcentajes(turnos, (1, 2, 3))}")


if __name__ == "__main__":
    main()
