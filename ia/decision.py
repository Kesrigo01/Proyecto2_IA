"""Decisión de un turno con Minimax: valor de cada acción, elegida, nodos y tiempo.

Regla de desempate: si varias acciones tienen el mismo valor, se elige la primera
en el orden fijo de juego.acciones(estado): quedarse antes que moverse; luego las
zonas vecinas por número de zona; y en cada destino, anzuelo, anzuelo con carnada
y red. Es la regla de max()/min() de Python (devuelven el primer extremo) y no
depende de reglas concretas: solo de la interfaz Juego.
"""

from dataclasses import dataclass
from time import perf_counter


@dataclass(frozen=True)
class Decision:
    valores: dict   # acción -> valor (Fraction), en el orden de juego.acciones
    elegida: object
    nodos: int      # nodos recorridos en esta decisión
    tiempo: float   # segundos

    @property
    def empatadas(self):
        """Acciones con el mismo valor que la elegida (incluida ella), en orden."""
        valor = self.valores[self.elegida]
        return [a for a, v in self.valores.items() if v == valor]

    @property
    def hubo_empate(self):
        return len(self.empatadas) > 1


def decidir(ia, estado):
    """Evalúa todas las acciones: la de mayor valor si juega MAX, la de menor si MIN."""
    inicio = perf_counter()
    nodos = ia.nodos
    valores = {a: ia.valor_accion(estado, a) for a in ia.juego.acciones(estado)}
    mejor = max if ia.juego.juega_max(estado) else min
    elegida = mejor(valores, key=valores.get)
    return Decision(valores, elegida, ia.nodos - nodos, perf_counter() - inicio)
