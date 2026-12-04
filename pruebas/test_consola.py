import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

import consola


def jugar(respuestas):
    """Juega por consola. Cuando se acaban las respuestas elige siempre la 1."""
    pendientes = list(respuestas)
    salida = io.StringIO()
    with patch("builtins.input", lambda _="": pendientes.pop(0) if pendientes else "1"):
        with redirect_stdout(salida):
            consola.main()
    return salida.getvalue()


class TestConsola(unittest.TestCase):
    def test_partida_completa_en_cada_juego(self):
        for opcion, nombre in (("1", "Juego base"), ("2", "Mal tiempo"),
                               ("3", "Carnada")):
            texto = jugar([opcion, "7"])
            self.assertIn(nombre, texto)
            self.assertEqual(texto.count("Nodos:"), 3)
            self.assertIn("Fin de la partida", texto)

    def test_repite_la_pregunta_si_la_opcion_no_vale(self):
        texto = jugar(["9", "hola", "1", "x", "7", "0", "99"])
        self.assertEqual(texto.count("Opción no válida"), 5)
        self.assertIn("Fin de la partida", texto)

    def test_la_semilla_repite_la_partida(self):
        def dados(texto):
            return [l for l in texto.splitlines() if l.startswith("Resultado:")]
        primera = dados(jugar(["1", "7"]))
        self.assertEqual(len(primera), 6)
        self.assertEqual(primera, dados(jugar(["1", "7"])))


if __name__ == "__main__":
    unittest.main()
