# Experimento 3: tres PNJ contra dos personas simuladas

Se reproduce con `python3 -m experimentos.tres_pnj 1000 2026`. Victorias, empates y derrotas
son del PNJ; el promedio es el de los resultados +1, 0, −1.

Partidas por combinación: 1000, semilla: 2026

## Juego base

| PNJ | Persona | Victorias | Empates | Derrotas | Promedio | Puntos PNJ | Puntos persona |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| minimax | azar | 738 (73.8%) | 44 (4.4%) | 218 (21.8%) | +0.520 | 4.13 | 2.53 |
| minimax | voraz | 526 (52.6%) | 33 (3.3%) | 441 (44.1%) | +0.085 | 3.73 | 4.30 |
| voraz | azar | 679 (67.9%) | 82 (8.2%) | 239 (23.9%) | +0.440 | 4.43 | 2.58 |
| voraz | voraz | 380 (38.0%) | 51 (5.1%) | 569 (56.9%) | -0.189 | 3.76 | 4.51 |
| azar | azar | 403 (40.3%) | 156 (15.6%) | 441 (44.1%) | -0.038 | 2.44 | 2.56 |
| azar | voraz | 217 (21.7%) | 79 (7.9%) | 704 (70.4%) | -0.487 | 2.20 | 4.47 |

## Mal tiempo

| PNJ | Persona | Victorias | Empates | Derrotas | Promedio | Puntos PNJ | Puntos persona |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| minimax | azar | 710 (71.0%) | 67 (6.7%) | 223 (22.3%) | +0.487 | 3.71 | 2.39 |
| minimax | voraz | 452 (45.2%) | 104 (10.4%) | 444 (44.4%) | +0.008 | 3.43 | 4.06 |
| voraz | azar | 666 (66.6%) | 99 (9.9%) | 235 (23.5%) | +0.431 | 4.32 | 2.40 |
| voraz | voraz | 432 (43.2%) | 89 (8.9%) | 479 (47.9%) | -0.047 | 3.86 | 4.03 |
| azar | azar | 414 (41.4%) | 139 (13.9%) | 447 (44.7%) | -0.033 | 2.42 | 2.48 |
| azar | voraz | 206 (20.6%) | 105 (10.5%) | 689 (68.9%) | -0.483 | 2.06 | 4.01 |

## Carnada

| PNJ | Persona | Victorias | Empates | Derrotas | Promedio | Puntos PNJ | Puntos persona |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| minimax | azar | 743 (74.3%) | 38 (3.8%) | 219 (21.9%) | +0.524 | 4.20 | 2.98 |
| minimax | voraz | 486 (48.6%) | 8 (0.8%) | 506 (50.6%) | -0.020 | 4.09 | 5.31 |
| voraz | azar | 672 (67.2%) | 77 (7.7%) | 251 (25.1%) | +0.421 | 4.95 | 3.01 |
| voraz | voraz | 288 (28.8%) | 44 (4.4%) | 668 (66.8%) | -0.380 | 3.91 | 5.59 |
| azar | azar | 433 (43.3%) | 108 (10.8%) | 459 (45.9%) | -0.026 | 3.01 | 3.12 |
| azar | voraz | 199 (19.9%) | 100 (10.0%) | 701 (70.1%) | -0.502 | 2.65 | 5.20 |

## Análisis

Cada promedio tiene un error estándar de cerca de 0.03 y la diferencia entre dos filas, de
cerca de 0.04: las diferencias menores que 0.08 no son concluyentes con 1 000 partidas.

- **Minimax da el mejor promedio en todos los casos.** La ventaja sobre el PNJ voraz es clara
  contra la persona voraz en el base (+0.085 contra −0.189) y en carnada (−0.020 contra
  −0.380). Contra la persona al azar (0.05 a 0.10) y en mal tiempo contra la voraz (0.055) es
  pequeña y no siempre concluyente.
- **Más puntos no es más victorias.** Contra la persona al azar, el PNJ voraz hace más puntos
  que minimax en los tres juegos (4.43 contra 4.13 en el base), pero gana menos partidas. El
  voraz maximiza puntos del turno; minimax, la probabilidad de terminar adelante.
- **Minimax no garantiza ganar a la voraz.** Supone una persona que juega lo mejor posible y
  solo asegura, en promedio, al menos el valor inicial (−0.118, −0.090 y −0.106). Los seis
  promedios de minimax lo superan, como debe ser.
- **En carnada la persona voraz queda a la par de minimax** (−0.020, no distinguible de 0). La
  carnada aumenta los puntos de la voraz (5.31 contra 4.30 en el base) y la persona juega
  primero.
- **El PNJ al azar es el peor contra la voraz** (cerca de −0.5). Azar contra azar da casi 0
  (entre −0.04 y −0.03): no hay diferencia apreciable entre jugar primero o segundo.
- **Las variantes:** en el mal tiempo, las dos personas hacen menos puntos que en el base; en
  carnada, más. Es coherente con las reglas de cada una.
