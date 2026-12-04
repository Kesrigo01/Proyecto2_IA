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

Notación: P = puntos de la persona, J = puntos del PNJ. El valor es
(probabilidad de que gane el PNJ) − (probabilidad de que gane la persona).

### 4.1 Turno 6: valor de cada nodo MAX

Cada fila es un resultado del turno 5. El PNJ, desde el Arrecife, puede pescar en Arrecife,
Manglar, Bahía o Mar abierto, con anzuelo o con red. Hay estorbo donde está la persona.

| Nodo | Persona en | P–J | Mejor acción del PNJ y cuenta | Valor |
| --- | --- | --- | --- | --- |
| A0 | Arrecife, sin pez | 2–2 | Manglar, anzuelo: 5/6 gana, 1/6 empata | 5/6 |
| A1 | Arrecife, pescó | 5–2 | Mar abierto, red: 1/2 saca el pez (6–5, gana) y 1/2 pierde: 1/2 − 1/2 | 0 |
| B0 | Manglar, sin pez | 2–2 | Manglar, anzuelo con estorbo: 2/3 gana, 1/3 empata | 2/3 |
| B1 | Manglar, pescó | 3–2 | Bahía, anzuelo: 2/3 gana (4–3), 1/3 pierde: 2/3 − 1/3 | 1/3 |
| C0 | Bahía, sin pez | 2–2 | Manglar, anzuelo: 5/6 gana, 1/6 empata | 5/6 |
| C1 | Bahía, pescó | 4–2 | Arrecife, anzuelo: 1/2 gana (5–4), 1/2 pierde: 1/2 − 1/2 | 0 |
| D0 | Mar abierto, sin pez | 2–2 | Manglar, anzuelo: 5/6 gana, 1/6 empata | 5/6 |
| D1 | Mar abierto, pescó | 6–2 | Arrecife, red: con 4 saca 2 peces (8–6, gana) 1/4; si no, pierde 3/4 | −1/2 |

Comprobación de las alternativas: valor de cada acción del PNJ (n/d = la zona se quedó sin
peces y moverse allí sin pescar no suma puntos).

| Nodo | Arr. anz. | Arr. red | Man. anz. | Man. red | Bah. anz. | Bah. red | Mar anz. | Mar red | Máx. |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A0 | 1/3 | 1/4 | **5/6** | 1/2 | 2/3 | 1/2 | 1/6 | 1/2 | 5/6 |
| A1 | −2/3 | −3/4 | −1 | −1 | −1 | −1 | −2/3 | **0** | 0 |
| B0 | 1/2 | 1/2 | **2/3** | 1/4 | 2/3 | 1/2 | 1/6 | 1/2 | 2/3 |
| B1 | 0 | 0 | −1/3 | −3/4 | **1/3** | 0 | −2/3 | 0 | 1/3 |
| C0 | 1/2 | 1/2 | **5/6** | 1/2 | 1/2 | 1/4 | 1/6 | 1/2 | 5/6 |
| C1 | **0** | 0 | −1 | −3/4 | n/d −1 | n/d −1 | −2/3 | 0 | 0 |
| D0 | 1/2 | 1/2 | **5/6** | 1/2 | 2/3 | 1/2 | 0 | 1/4 | 5/6 |
| D1 | −1 | **−1/2** | −1 | −1 | −1 | −1 | n/d −1 | n/d −1 | −1/2 |

Ejemplos: en A0, Arrecife con red y estorbo solo saca 1 pez con la cara 4 (1/4). En B1,
Manglar con red y estorbo solo empata con la cara 4 y pierde con las demás: 3/4·(−1) + 1/4·0 =
−3/4. En C1 el Manglar suma como mucho 1 pez con anzuelo (4–3, pierde).

### 4.2 Turno 5: nodo MIN

```
MIN (persona)
 |-- Arrecife, anzuelo (estorbo, pide 5)  AZAR: 2/3 A0 + 1/3 A1 = 2/3·5/6 + 1/3·0      =  5/9
 |-- Manglar, anzuelo (pide 2)            AZAR: 1/6 B0 + 5/6 B1 = 1/6·2/3 + 5/6·1/3    =  7/18
 |-- Bahía, anzuelo (pide 3)              AZAR: 1/3 C0 + 2/3 C1 = 1/3·5/6 + 2/3·0      =  5/18  <-- mínimo
 +-- Mar abierto, anzuelo (pide 6)        AZAR: 5/6 D0 + 1/6 D1 = 5/6·5/6 − 1/6·1/2    = 11/18
```

**Valor del nodo MIN = 5/18**, igual al del programa (`pruebas/test_arbol_informe.py`). La
persona fue a la Bahía, como en la partida real, sacó el pez (6 en el d6) y dejó al PNJ en C1. Allí el PNJ empata
en valor 0 entre tres acciones (Arrecife con anzuelo, Arrecife con red y Mar abierto con red) y
el desempate elige la primera: Arrecife con anzuelo. Sacó 6 y ganó 5 a 4.

### 4.3 Desempate

Se elige la primera acción en el orden fijo de las acciones legales: quedarse antes que
moverse, vecinas por número de zona y, en cada destino, anzuelo, anzuelo con carnada y red
(`ia/decision.py`).
