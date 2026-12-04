# Guía de sustentación (Kevin)

## Demostración

1. `python3 consola.py < docs/partidas/base_semilla20_entradas.txt` (partida con semilla 20), o
   `python3 consola.py` y jugarla a mano: 1, 20, 4, 5, 3.
2. Explicar la decisión del PNJ en el turno 6: tres acciones valen 0 y el desempate elige la
   primera, Arrecife con anzuelo. Cuenta: gana 5–4 con 1/2 y pierde con 1/2, luego 0.
3. Explicar el turno 4: Arrecife con anzuelo vale 13/27 y es el mayor. Moverse al puerto vale
   −2/9.

## Preguntas probables

| Pregunta | Respuesta | Dónde |
| --- | --- | --- |
| ¿Qué es un nodo de azar? | Suma de los valores de sus hijos por su probabilidad exacta | `ia/minimax.py`, `valor_accion` |
| ¿Por qué no se corta la búsqueda? | Son 6 turnos; con caché el árbol se recorre completo | `ia/minimax.py` |
| ¿Por qué sirve el caché? | `Estado` es inmutable y su valor no depende de cómo se llegó | `juego/estado.py` |
| ¿Cómo se juntan resultados del dado? | Caras con los mismos peces capturados dan el mismo estado | `juego/pesca.py`, `resultados` |
| ¿Qué pasa con estorbo en la red? | Se resta 1 antes de aplicar el tope de peces | `juego/pesca.py` |
| ¿Cómo se desempata? | Primera acción en el orden fijo | `ia/decision.py` |
| ¿Qué cambia la carnada? | Umbral 1 menos, se gasta aunque falle | `juego/carnada.py`, `juego/pesca.py` |
| ¿Qué cambia el mal tiempo? | Un nodo de azar más: 1/4 de perder 1 punto y volver al puerto | `juego/mal_tiempo.py` |
| ¿Usa dados el minimax? | No; `juego/dados.py` solo sirve para jugar partidas | `juego/dados.py` |
| ¿Por qué el PNJ no maximiza puntos? | Maximiza la probabilidad de ganar menos la de perder | ejemplo 4.1 del enunciado |

## Pendiente

- [ ] Rehacer en papel el árbol de `docs/informe_1.md`.
- [ ] Simulacro con Pablo (criterio de la issue).
