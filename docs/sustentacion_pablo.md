# Guía de sustentación (Pablo)

Me toca el núcleo minimax, el caché, los experimentos 2 y 4 y el Informe II.

## Demostración

1. Abrir `ia/minimax.py` y recorrer las dos funciones:
   - `valor(estado)`: si es terminal devuelve la utilidad; si no, calcula el valor de cada
     acción y toma el máximo (PNJ) o el mínimo (persona).
   - `valor_accion(estado, accion)`: es el nodo de azar. Suma `p * valor(nuevo)` sobre la lista
     que da `juego.resultados`.
2. `python3 -m experimentos.minimax_vs_minimax 2000`: tarda unos segundos y muestra que el
   promedio queda cerca del valor inicial en los tres juegos.
3. `python3 consola.py`, elegir mal tiempo e ir al Arrecife para mostrar el d4 de la tormenta.
4. Si hay tiempo, `python3 -m experimentos.medir_cache` (cerca de 45 s): mismo valor con y sin
   caché, entre 12 y 19 veces menos nodos.

## Preguntas probables

| Pregunta | Respuesta | Dónde |
| --- | --- | --- |
| ¿Qué hace un nodo MAX, uno MIN y uno de azar? | MAX (PNJ) toma el mayor valor de sus acciones, MIN (persona) el menor y el de azar suma valor por probabilidad | `ia/minimax.py` |
| ¿Por qué el nodo de azar va entre la acción y el estado siguiente? | La acción se elige antes de lanzar el dado; el resultado depende del dado | `valor_accion` |
| ¿De dónde salen las probabilidades? | `peces_por_cara` da los peces de cada cara; las caras iguales se juntan y la probabilidad es cuántas caras / 6 o / 4 | `juego/pesca.py` |
| ¿Por qué `Fraction` y no `float`? | Los valores son exactos (−17/144) y los empates se comparan sin errores de redondeo | `juego/pesca.py` |
| ¿Hasta qué profundidad busca? | Hasta el final: son 6 turnos y con caché el juego más grande se calcula en unos 3 s | `ia/minimax.py` |
| ¿Qué guarda el caché? | El valor de cada estado ya calculado, con el estado como clave | `self.cache` |
| ¿Por qué es correcto usar el caché? | El valor de un estado no depende de cómo se llegó a él, y `Estado` guarda todo lo que importa: zonas, peces, puntos, red, carnada y turno | `juego/estado.py` |
| ¿Por qué `Estado` es inmutable? | `frozen=True` lo hace hasheable, y se puede usar como clave de diccionario | `juego/estado.py` |
| ¿Cuánto ahorra el caché? | 708 967 nodos a 56 871 en el base (12.5 veces); 18.9 veces en carnada | `docs/experimento2.md` |
| ¿Cómo se cuentan los nodos? | Cada estado calculado y cada nodo de azar suman 1; lo que sale del caché no suma | `self.nodos` |
| ¿Cómo sirve el mismo minimax para las variantes? | Solo usa la interfaz `Juego`; mal tiempo cambia `resultados` y carnada cambia `inicial` | `juego/juego.py` |
| ¿Cómo se comprueba que el cálculo está bien? | Experimento 2: el promedio de 10 000 partidas coincide con el valor inicial a menos de 2 errores estándar | `docs/experimento2.md` |
| ¿Qué es el error estándar? | Cuánto se espera que varíe el promedio por azar; con 10 000 partidas es cerca de 0.01 | `experimentos/minimax_vs_minimax.py` |
| ¿Quién tiene ventaja? | La persona, si abre con Bahía + anzuelo: valor −0.118 en el base | `docs/experimento1.md` |
| ¿Qué cambia el mal tiempo? | El PNJ deja el Arrecife (53.9% de sus turnos a 24.8%) y se queda en la Bahía; hay más empates | `docs/experimento4.md` |
| ¿Qué cambia la carnada? | Se usa en el segundo turno y en el Arrecife; el PNJ abre en el Manglar si la persona ya sacó un pez de la Bahía | `docs/experimento4.md` |
| ¿Por qué el PNJ se queda en el puerto con mal tiempo? | Pasa en el tercer turno con la partida decidida: todas las acciones valen lo mismo y el desempate elige quedarse | `docs/experimento4.md` |

## Números para tener a mano

| | Base | Mal tiempo | Carnada |
| --- | ---: | ---: | ---: |
| Valor inicial | −17/144 (−0.1181) | −4999/55296 (−0.0904) | −61/576 (−0.1059) |
| Promedio minimax contra minimax | −0.1340 | −0.0794 | −0.0910 |
| Nodos con caché | 56 871 | 134 512 | 249 587 |
| Nodos sin caché | 708 967 | 1 878 537 | 4 717 156 |

## Pendiente

- [ ] Repasar el árbol de la sección 4 del informe (lo explica Kevin, pero puede preguntarme a mí).
- [ ] Simulacro con Kevin (criterio de la issue).
