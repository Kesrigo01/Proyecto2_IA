"""Juego por consola: la persona contra el PNJ.

Uso: python3 consola.py
"""

from ia.decision import decidir
from ia.minimax import Minimax
from juego.carnada import Carnada
from juego.dados import Dados
from juego.estado import PERSONA, PNJ, TURNOS_TOTALES
from juego.juego import JuegoBase
from juego.mal_tiempo import MalTiempo
from juego.mapa import Zona

JUEGOS = (JuegoBase, MalTiempo, Carnada)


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


def mostrar_estado(juego, estado):
    con_carnada = any(juego.inicial().carnadas)
    print(f"\n--- Turno {estado.turno + 1} de {TURNOS_TOTALES} ---")
    for nombre, j in (("Persona", PERSONA), ("PNJ", PNJ)):
        red = "usada" if estado.red_usada[j] else "disponible"
        carnada = f", carnadas {estado.carnadas[j]}" if con_carnada else ""
        print(f"{nombre}: {estado.zonas[j].name}, {estado.puntos[j]} puntos, "
              f"red {red}{carnada}")
    print("Peces:", ", ".join(f"{z.name} {estado.peces[z]}"
                              for z in Zona if z != Zona.PUERTO))


def turno_persona(juego, estado):
    acciones = juego.acciones(estado)
    return acciones[elegir_opcion("Tu turno:", acciones)]


def turno_pnj(juego, estado):
    """Elige la acción de mayor valor (regla de desempate en ia/decision.py)."""
    d = decidir(Minimax(juego), estado)
    print("Turno del PNJ:")
    for accion, valor in d.valores.items():
        print(f"  {accion}: {valor} ({float(valor):.4f})")
    print(f"Nodos: {d.nodos}, tiempo: {d.tiempo:.3f} s")
    if d.hubo_empate:
        print("Empate: se elige la primera acción en el orden de juego.acciones")
    return d.elegida


def main():
    juego = JUEGOS[elegir_opcion("Elige el juego:", [j.nombre for j in JUEGOS])]()
    dados = Dados(pedir_semilla())
    estado = juego.inicial()
    while not juego.es_terminal(estado):
        mostrar_estado(juego, estado)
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
