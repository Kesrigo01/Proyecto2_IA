"""Juego por consola: la persona contra el PNJ.

Uso: python3 consola.py
"""

from time import perf_counter

from ia.minimax import Minimax
from juego.dados import Dados
from juego.estado import PERSONA, PNJ, TURNOS_TOTALES
from juego.juego import JuegoBase
from juego.mal_tiempo import MalTiempo
from juego.mapa import Zona

JUEGOS = (JuegoBase, MalTiempo)


def elegir_opcion(titulo, opciones):
    print(titulo)
    for i, opcion in enumerate(opciones, 1):
        print(f"  {i}. {opcion}")
    while True:
        texto = input("Opción: ").strip()
        if texto.isdecimal() and 1 <= int(texto) <= len(opciones):
            return int(texto) - 1
        print("Opción no válida")


def pedir_semilla():
    while True:
        texto = input("Semilla (Enter para una al azar): ").strip()
        if not texto:
            return None
        if texto.isdecimal():
            return int(texto)
        print("Opción no válida")


def mostrar_estado(estado):
    print(f"\n--- Turno {estado.turno + 1} de {TURNOS_TOTALES} ---")
    for nombre, j in (("Persona", PERSONA), ("PNJ", PNJ)):
        red = "usada" if estado.red_usada[j] else "disponible"
        print(f"{nombre}: {estado.zonas[j].name}, {estado.puntos[j]} puntos, red {red}")
    print("Peces:", ", ".join(f"{z.name} {estado.peces[z]}"
                              for z in Zona if z != Zona.PUERTO))


def turno_persona(juego, estado):
    acciones = juego.acciones(estado)
    return acciones[elegir_opcion("Tu turno:", acciones)]


def turno_pnj(juego, estado):
    """Elige la acción de mayor valor. Si hay empate, la primera de la lista."""
    ia = Minimax(juego)
    inicio = perf_counter()
    valores = {a: ia.valor_accion(estado, a) for a in juego.acciones(estado)}
    tiempo = perf_counter() - inicio
    elegida = max(valores, key=valores.get)
    print("Turno del PNJ:")
    for accion, valor in valores.items():
        print(f"  {accion}: {valor} ({float(valor):.4f})")
    print(f"Nodos: {ia.nodos}, tiempo: {tiempo:.3f} s")
    return elegida


def main():
    juego = JUEGOS[elegir_opcion("Elige el juego:", [j.nombre for j in JUEGOS])]()
    dados = Dados(pedir_semilla())
    estado = juego.inicial()
    while not juego.es_terminal(estado):
        mostrar_estado(estado)
        turno = turno_persona if estado.jugador == PERSONA else turno_pnj
        accion = turno(juego, estado)
        estado, texto = juego.lanzar(estado, accion, dados)
        print(f"Acción: {accion}")
        print(f"Resultado: {texto}")
    resultado = {1: "gana el PNJ", -1: "gana la persona", 0: "empate"}
    print(f"\nFin de la partida: {resultado[juego.utilidad(estado)]} "
          f"(persona {estado.puntos[PERSONA]}, PNJ {estado.puntos[PNJ]})")


if __name__ == "__main__":
    main()
