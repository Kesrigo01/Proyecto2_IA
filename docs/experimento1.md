# Experimento 1: valor inicial y primeras acciones

Se reproduce con `python3 -m experimentos.valor_inicial`. Los valores son exactos y van
desde el punto de vista del PNJ: la persona (MIN) prefiere el menor. ✓ marca la elegida.
Los nodos y valores no cambian entre ejecuciones; el tiempo sí.

## Juego base
Valor inicial: `-17/144` (-0.1181)
Ventaja: persona
Nodos: 56870 | Tiempo: 0.563924 s

| Primera acción de la persona | Valor exacto | Decimal |
| --- | ---: | ---: |
| PUERTO + sin pesca | `1021/1728` | 0.5909 |
| MANGLAR + anzuelo | `109/2592` | 0.0421 |
| MANGLAR + red | `205/864` | 0.2373 |
| BAHIA + anzuelo ✓ | `-17/144` | -0.1181 |
| BAHIA + red | `41/5184` | 0.0079 |

## Mal tiempo
Valor inicial: `-4999/55296` (-0.0904)
Ventaja: persona
Nodos: 134511 | Tiempo: 1.655354 s

| Primera acción de la persona | Valor exacto | Decimal |
| --- | ---: | ---: |
| PUERTO + sin pesca | `475/1024` | 0.4639 |
| MANGLAR + anzuelo | `2251/20736` | 0.1086 |
| MANGLAR + red | `1963/6912` | 0.2840 |
| BAHIA + anzuelo ✓ | `-4999/55296` | -0.0904 |
| BAHIA + red | `1097/49152` | 0.0223 |

## Carnada
Valor inicial: `-61/576` (-0.1059)
Ventaja: persona
Nodos: 249586 | Tiempo: 2.685487 s

| Primera acción de la persona | Valor exacto | Decimal |
| --- | ---: | ---: |
| PUERTO + sin pesca | `2/3` | 0.6667 |
| MANGLAR + anzuelo | `433/7776` | 0.0557 |
| MANGLAR + anzuelo con carnada | `91/864` | 0.1053 |
| MANGLAR + red | `1285/5184` | 0.2479 |
| BAHIA + anzuelo ✓ | `-61/576` | -0.1059 |
| BAHIA + anzuelo con carnada | `-415/5184` | -0.0801 |
| BAHIA + red | `19/864` | 0.0220 |

## ¿Qué le conviene hacer a la persona?

Empezar con **Bahía + anzuelo** en los tres juegos: es la acción de menor valor y la única
negativa, salvo en Carnada, donde Bahía + anzuelo con carnada (−0.0801) también lo es.

- **No conviene usar la red al abrir.** En la Bahía, la red promedia 1.5 puntos contra 1.33
  del anzuelo, pero su valor es peor en los tres juegos (por ejemplo, 0.0079 contra −0.1181
  en el base). El valor cuenta también lo que se pierde al gastar la red, que es única.
- **No conviene gastar la carnada al abrir.** Subir la captura en Bahía de 4/6 a 5/6 no
  compensa: el valor pasa de −0.1059 a −0.0801.
- **Quedarse en el puerto es lo peor**, porque se regala uno de los tres turnos.

## ¿Quién tiene ventaja?

La **persona**, en los tres juegos, porque el valor inicial es negativo: −0.1181 (base),
−0.0904 (mal tiempo) y −0.1059 (carnada). La ventaja es pequeña: el valor es la utilidad
esperada cuando los dos juegan lo mejor posible. Las dos variantes la reducen, y más el mal
tiempo. Depende de acertar la primera jugada: con Bahía + red o cualquier acción en el
Manglar el valor ya es positivo, o sea, favorable al PNJ.
