import unittest

from experimentos.tres_pnj import enfrentar
from juego.juego import JuegoBase


class TestTresPNJ(unittest.TestCase):
    def test_seis_combinaciones_reproducibles(self):
        filas = enfrentar(JuegoBase(), 10, 42)
        self.assertEqual(len({(f.pnj, f.persona) for f in filas}), 6)
        for f in filas:
            self.assertEqual(f.victorias + f.empates + f.derrotas, 10)
        self.assertEqual(filas, enfrentar(JuegoBase(), 10, 42))


if __name__ == "__main__":
    unittest.main()
