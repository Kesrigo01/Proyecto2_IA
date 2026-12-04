# Informe I: variante, estado, nodos de azar y árbol a mano

## 1. Variante

El enunciado pide una variante en la sección 1 y las dos en el título de la sección 3; se
implementaron las dos. Solo cambian las reglas (`juego/carnada.py`, `juego/mal_tiempo.py`):
el código de minimax es el mismo. Los experimentos 2 y 4 comparan el juego base con mal
tiempo; los experimentos 1 y 3 cubren los tres juegos.

## 2. Representación del estado

`juego/estado.py` define `Estado`, una estructura inmutable y hasheable, por lo que sirve
como clave del caché de minimax.

| Campo | Contenido |
| --- | --- |
| `zonas` | zona de cada lancha, en orden (persona, PNJ) |
| `peces` | peces que quedan por zona; el puerto siempre tiene 0 |
| `puntos` | puntos de cada jugador |
| `red_usada` | si cada jugador ya gastó la red |
| `turno` | turnos ya jugados, de 0 a 6; si es par mueve la persona |
| `carnadas` | carnadas que le quedan a cada uno |

- **Juego base:** `carnadas = (0, 0)`, así que la acción con carnada nunca es legal.
- **Carnada:** la partida empieza con `carnadas = (1, 1)`.
- **Mal tiempo:** no necesita campos nuevos. La tormenta cambia `zonas` y `puntos`.

Una acción une navegar y pescar (`Accion(destino, pesca)`).

## 3. Nodos de azar y probabilidades

Las probabilidades son fracciones exactas (`Fraction`) y los resultados que dejan el mismo
estado se juntan. Minimax no lanza dados.

**Anzuelo (d6):** probabilidad de capturar 1 pez; entre paréntesis, el mínimo del dado.

| Zona | Sin carnada | Con carnada | Con rival, sin carnada | Con rival, con carnada |
| --- | --- | --- | --- | --- |
| Manglar | 5/6 (2) | 1 (1) | 2/3 (3) | 5/6 (2) |
| Bahía | 2/3 (3) | 5/6 (2) | 1/2 (4) | 2/3 (3) |
| Arrecife | 1/2 (4) | 2/3 (3) | 1/3 (5) | 1/2 (4) |
| Mar abierto | 1/6 (6) | 1/3 (5) | 0 (imposible) | 1/6 (6) |

El juego base usa solo las columnas sin carnada.

**Red (d4), con al menos 2 peces en la zona:** si quedan menos, la captura se limita a los
que hay y los casos se juntan.

| | 0 peces | 1 pez | 2 peces |
| --- | --- | --- | --- |
| Sin rival | 1/2 | 1/4 | 1/4 |
| Con rival | 3/4 | 1/4 | 0 |

**Mal tiempo:** tras pescar en Arrecife o Mar abierto hay otro nodo de azar: con 1/4 la lancha
pierde 1 punto (mínimo 0) y vuelve al puerto; con 3/4 no pasa nada. Se multiplica por la
probabilidad de la pesca. Por ejemplo, anzuelo en Arrecife sin rival: 3/8 pez sin tormenta, 1/8
pez con tormenta, 3/8 sin pez ni tormenta y 1/8 sin pez y con tormenta.

## 4. Árbol de los dos últimos turnos, a mano

Partida real del juego base, minimax contra minimax, semilla 20: el log está en
`docs/partidas/base_semilla20.txt` y se repite desde la raíz con
`python3 consola.py < docs/partidas/base_semilla20_entradas.txt`.

**Estado antes del turno 5:** juega la persona (MIN). Van 2 a 2 y las dos lanchas están en el
Arrecife. Quedan 3 peces en Manglar, 1 en Bahía, 4 en Arrecife y 1 en Mar abierto. La persona
ya usó la red; el PNJ no.

P = puntos de la persona, J = puntos del PNJ.

### 4.1 Método

Se calcula de abajo hacia arriba: primero el turno 6 (MAX) y después el turno 5 (MIN).

Sea D = P − J la ventaja de la persona antes del turno 6 y g los puntos que saca el PNJ. Si
g > D gana (+1), si g = D empata (0) y si g < D pierde (−1). El valor de una acción es
(probabilidad de ganar) − (probabilidad de perder).

Sin estorbo, desde el Arrecife el PNJ tiene estas opciones:

| Acción | Puntos g y probabilidad |
| --- | --- |
| Arrecife, anzuelo (pide 4) | 3 con 1/2; 0 con 1/2 |
| Arrecife, red | 0 con 1/2; 3 con 1/4; 6 con 1/4 |
| Manglar, anzuelo (pide 2) | 1 con 5/6; 0 con 1/6 |
| Manglar, red | 0 con 1/2; 1 con 1/4; 2 con 1/4 |
| Bahía, anzuelo (pide 3; queda 1 pez) | 2 con 2/3; 0 con 1/3 |
| Bahía, red (tope de 1 pez) | 2 con 1/2; 0 con 1/2 |
| Mar abierto, anzuelo (pide 6; queda 1 pez) | 4 con 1/6; 0 con 5/6 |
| Mar abierto, red (tope de 1 pez) | 4 con 1/2; 0 con 1/2 |

Donde está la persona hay estorbo: el anzuelo pide 1 más y la red saca 1 pez menos (1 pez
con 1/4, solo con la cara 4). Si la zona ya no tiene peces, g = 0.

### 4.2 Turno 6: los ocho nodos MAX

El nombre indica adónde fue la persona (A Arrecife, B Manglar, C Bahía, D Mar abierto) y si
sacó 1 pez (1) o ninguno (0).

**Nodos con D = 0 (2–2).** Cualquier pez gana y no sacar nada empata, así que el valor de
cada acción es la probabilidad de sacar al menos un pez.

| Nodo | Arr. anz. | Arr. red | Man. anz. | Man. red | Bah. anz. | Bah. red | Mar anz. | Mar red | Máximo |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A0 (estorbo en Arrecife) | 1/3 | 1/4 | **5/6** | 1/2 | 2/3 | 1/2 | 1/6 | 1/2 | 5/6 |
| B0 (estorbo en Manglar) | 1/2 | 1/2 | **2/3** | 1/4 | 2/3 | 1/2 | 1/6 | 1/2 | 2/3 |
| C0 (estorbo en Bahía) | 1/2 | 1/2 | **5/6** | 1/2 | 1/2 | 1/4 | 1/6 | 1/2 | 5/6 |
| D0 (estorbo en Mar abierto) | 1/2 | 1/2 | **5/6** | 1/2 | 2/3 | 1/2 | 0 | 1/4 | 5/6 |

**A1: la persona sacó un pez en el Arrecife (5–2, D = 3; estorbo en Arrecife).**

- Arrecife, anzuelo (pide 5): empata con 1/3, pierde con 2/3 → −2/3.
- Arrecife, red: 1 pez empata con 1/4, pierde con 3/4 → −3/4.
- Manglar y Bahía: sacan 2 puntos como mucho, menos que 3 → −1 con cualquier pesca.
- Mar abierto, anzuelo: gana con 1/6, pierde con 5/6 → −2/3.
- Mar abierto, red: gana con 1/2, pierde con 1/2 → **0**.

Máximo: **0**.

**B1: la persona sacó un pez en el Manglar (3–2, D = 1; estorbo en Manglar).**

- Arrecife, anzuelo: 1/2 − 1/2 = 0. Arrecife, red: 1/2 − 1/2 = 0.
- Manglar, anzuelo (pide 3): empata con 2/3, pierde con 1/3 → −1/3.
- Manglar, red: empata con 1/4, pierde con 3/4 → −3/4.
- Bahía, anzuelo: gana con 2/3, pierde con 1/3 → **1/3**.
- Bahía, red: 1/2 − 1/2 = 0.
- Mar abierto, anzuelo: 1/6 − 5/6 = −2/3. Mar abierto, red: 1/2 − 1/2 = 0.

Máximo: **1/3**.

**C1: la persona sacó el único pez de la Bahía (4–2, D = 2; la Bahía queda vacía).**

- Arrecife, anzuelo: gana con 1/2, pierde con 1/2 → **0**. Arrecife, red: 1/2 − 1/2 = 0.
- Manglar, anzuelo: 1 punto no alcanza → −1.
- Manglar, red: 2 peces empatan con 1/4; pierde con 3/4 → −3/4.
- Bahía sin pesca: −1.
- Mar abierto, anzuelo: 1/6 − 5/6 = −2/3. Mar abierto, red: 1/2 − 1/2 = 0.

Máximo: **0**, con tres acciones empatadas.

**D1: la persona sacó el único pez de Mar abierto (6–2, D = 4; Mar abierto queda vacío).**

- Arrecife, anzuelo: 3 puntos no alcanzan → −1.
- Arrecife, red: 2 peces dan 6 puntos y ganan con 1/4; con 0 o 1 pez pierde, 3/4 →
  1/4 − 3/4 = **−1/2**.
- Manglar y Bahía: 2 puntos como mucho → −1. Mar abierto sin pesca: −1.

Máximo: **−1/2**.

### 4.3 Turno 5: nodo MIN

La persona está en el Arrecife y ya usó la red: solo puede usar anzuelo.

```
MIN (persona)
 |-- Arrecife (estorbo, pide 5)  2/3·A0 + 1/3·A1 = 2/3·5/6 + 1/3·0     = 10/18         =  5/9
 |-- Manglar (pide 2)            1/6·B0 + 5/6·B1 = 1/6·2/3 + 5/6·1/3   = 2/18 + 5/18   =  7/18
 |-- Bahía (pide 3)              1/3·C0 + 2/3·C1 = 1/3·5/6 + 2/3·0     = 5/18          =  5/18  <-- mínimo
 +-- Mar abierto (pide 6)        5/6·D0 + 1/6·D1 = 5/6·5/6 + 1/6·(−1/2) = 25/36 − 3/36 = 11/18
```

**Valor del nodo MIN = 5/18**, igual al del programa (`pruebas/test_arbol_informe.py`). En la
partida la persona fue a la Bahía, sacó el pez (6 en el d6) y dejó al PNJ en C1. Allí empatan en
0 Arrecife con anzuelo, Arrecife con red y Mar abierto con red; el desempate elige la primera.
El PNJ sacó 6 y ganó 5 a 4.

### 4.4 Desempate

Se elige la primera acción en el orden fijo de las acciones legales: quedarse antes que
moverse, vecinas por número de zona y, en cada destino, anzuelo, anzuelo con carnada y red
(`ia/decision.py`).
