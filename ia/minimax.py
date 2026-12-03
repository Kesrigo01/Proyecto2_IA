"""Minimax con nodos de azar, hasta el final de la partida.

Solo usa la interfaz Juego, así que sirve igual para el juego base y las variantes.
"""


class Minimax:
    def __init__(self, juego):
        self.juego = juego

    def valor(self, estado):
        """Valor exacto del estado: nodo terminal, MAX o MIN."""
        if self.juego.es_terminal(estado):
            return self.juego.utilidad(estado)
        valores = [self.valor_accion(estado, accion)
                   for accion in self.juego.acciones(estado)]
        return max(valores) if self.juego.juega_max(estado) else min(valores)

    def valor_accion(self, estado, accion):
        """Nodo de azar: suma de los valores por su probabilidad."""
        return sum(p * self.valor(nuevo)
                   for p, nuevo in self.juego.resultados(estado, accion))
