# Experimento 2: minimax contra minimax

Se reproduce con `python3 -m experimentos.minimax_vs_minimax 10000 2026`. Los dos lados juegan
con minimax; el promedio es el de los resultados +1, 0 y −1 desde el punto de vista del PNJ.
Si el programa calcula bien, ese promedio tiene que acercarse al valor del estado inicial.

Partidas por juego: 10 000, semilla: 2026

| Juego | PNJ gana | Empates | Persona gana | Promedio | Valor inicial | Diferencia | Error estándar |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Base | 4271 | 118 | 5611 | −0.1340 | −0.1181 | −0.0159 | 0.0099 |
| Mal tiempo | 4279 | 648 | 5073 | −0.0794 | −0.0904 | +0.0110 | 0.0096 |
| Carnada | 4454 | 182 | 5364 | −0.0910 | −0.1059 | +0.0149 | 0.0099 |

Las tres diferencias son menores que dos errores estándar (1.6, 1.1 y 1.5), así que el promedio
de las partidas jugadas coincide con el valor que calcula minimax. Las diferencias cambian de
signo entre juegos, lo que se espera si vienen del azar de los dados y no de un error del cálculo.

## Caché

Se reproduce con `python3 -m experimentos.medir_cache`. Es el cálculo del valor del estado
inicial; el tiempo cambia entre ejecuciones y los nodos no.

| Juego | Nodos con caché | Nodos sin caché | Reducción | Tiempo con caché | Tiempo sin caché |
| --- | ---: | ---: | ---: | ---: | ---: |
| Base | 56 871 | 708 967 | 12.5 veces | 0.63 s | 4.03 s |
| Mal tiempo | 134 512 | 1 878 537 | 14.0 veces | 1.85 s | 12.64 s |
| Carnada | 249 587 | 4 717 156 | 18.9 veces | 2.64 s | 23.88 s |

El valor es el mismo con y sin caché en los tres juegos. El caché sirve porque a un mismo estado
se llega por caminos distintos (por ejemplo, los dos jugadores pueden visitar las mismas zonas
en otro orden) y su valor no depende del camino. La reducción es mayor en los juegos con más
nodos: la carnada agrega una acción en cada zona con peces y el mal tiempo, un nodo de azar más.
