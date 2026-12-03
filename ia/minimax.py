"""Minimax con nodos de azar, hasta el final de la partida.

Solo usa la interfaz Juego, así que sirve igual para el juego base y las variantes.
"""


class Minimax:
    def __init__(self, juego, usar_cache=True):
        self.juego = juego
        self.usar_cache = usar_cache
        self.cache = {}
        self.nodos = 0  # nodos calculados; los que salen del caché no cuentan

    def valor(self, estado):
        """Valor exacto del estado: nodo terminal, MAX o MIN."""
        if estado in self.cache:
            return self.cache[estado]
        self.nodos += 1
        if self.juego.es_terminal(estado):
            valor = self.juego.utilidad(estado)
        else:
            valores = [self.valor_accion(estado, accion)
                       for accion in self.juego.acciones(estado)]
            valor = max(valores) if self.juego.juega_max(estado) else min(valores)
        if self.usar_cache:
            self.cache[estado] = valor
        return valor

    def valor_accion(self, estado, accion):
        """Nodo de azar: suma de los valores por su probabilidad."""
        self.nodos += 1
        return sum(p * self.valor(nuevo)
                   for p, nuevo in self.juego.resultados(estado, accion))
