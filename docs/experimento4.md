# Experimento 4: juego base contra las variantes

Se reproduce con `python3 -m experimentos.comparar_variante 10000 2026`. Los dos lados juegan con
minimax en los tres juegos y con las mismas semillas. El valor inicial y el promedio van desde
el punto de vista del PNJ; los porcentajes de zonas y pescas cuentan turnos, no partidas.

Partidas por juego: 10 000, semilla: 2026

## Resultados generales

| Juego | Valor inicial | Promedio | PNJ gana | Empates | Persona gana | Puntos persona | Puntos PNJ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Base | −0.1181 | −0.1340 | 4271 | 118 | 5611 | 4.69 | 3.47 |
| Mal tiempo | −0.0904 | −0.0794 | 4279 | 648 | 5073 | 4.37 | 3.44 |
| Carnada | −0.1059 | −0.0910 | 4454 | 182 | 5364 | 5.02 | 3.95 |

La mejor primera jugada de la persona es **Bahía + anzuelo** en los tres juegos. El error
estándar de cada promedio es de cerca de 0.01, así que los tres promedios coinciden con su
valor inicial dentro de dos errores estándar, como en el experimento 2.

## Zonas que elige el PNJ

| Juego | Manglar | Bahía | Arrecife | Mar abierto | Puerto |
| --- | ---: | ---: | ---: | ---: | ---: |
| Base | 2.4% | 39.2% | 53.9% | 4.5% | 0.0% |
| Mal tiempo | 1.2% | 68.9% | 24.8% | 2.6% | 2.5% |
| Carnada | 25.4% | 17.3% | 53.0% | 4.3% | 0.0% |

Por turno del PNJ (primero, segundo y tercero):

| Juego | Turno 1 | Turno 2 | Turno 3 |
| --- | --- | --- | --- |
| Base | Bahía 100% | Arrecife 91.9%, Bahía 8.1% | Arrecife 69.9%, Mar abierto 13.5% |
| Mal tiempo | Bahía 100% | Bahía 62.3%, Arrecife 37.7% | Bahía 44.4%, Arrecife 36.7% |
| Carnada | Manglar 66.3%, Bahía 33.6% | Arrecife 88.9% | Arrecife 70.0%, Mar abierto 12.9% |

## Variante B: mal tiempo

El PNJ evita las zonas con tormenta. En el juego base pasa más de la mitad de sus turnos en el
Arrecife (53.9%); con mal tiempo baja al 24.8% y se queda en la Bahía (68.9%). El cambio se ve
desde el segundo turno: en el base va al Arrecife el 91.9% de las veces y con mal tiempo solo
el 37.7%. El Mar abierto, que ya era raro, pasa del 4.5% al 2.6%. El 2.5% de turnos en el
puerto son terceros turnos después de que una tormenta lo devolvió allí, casi siempre con la
partida ya decidida (por ejemplo, 1 punto contra 4): todas las acciones valen lo mismo y la
regla de desempate elige quedarse.

La persona cambia menos: sigue repartida entre Bahía (45.3%) y Arrecife (45.0%), y solo deja
el Mar abierto (de 5.5% a 2.4%).

Las tormentas quitan puntos a los dos y las partidas quedan más parejas: los empates pasan de
118 a 648 y el valor inicial sube de −0.1181 a −0.0904. La persona sigue con ventaja, pero
menor.

## Variante A: carnada

La persona usa la carnada en el 96.1% de las partidas y el PNJ en el 76.3%. Ninguno la gasta
en el primer turno: se usa sobre todo en el segundo (75.8% de las veces para la persona y
77.7% para el PNJ) y el resto en el tercero.

| Quién | Manglar | Bahía | Arrecife | Mar abierto |
| --- | ---: | ---: | ---: | ---: |
| Persona | 0.0% | 5.7% | 85.0% | 9.3% |
| PNJ | 2.5% | 4.7% | 92.8% | 0.0% |

La carnada se gasta en el Arrecife porque allí cada pez vale 3 puntos y hay 4 peces: subir
la probabilidad de captura rinde más que en el Manglar o la Bahía. La persona también la
lleva al Mar abierto (9.3%), y por eso visita esa zona mucho más que en el base (16.1% contra
5.5% de sus turnos).

Lo más distinto es el primer turno del PNJ. En el base siempre va a la Bahía; con carnada va
al Manglar el 66.3% de las veces. Ocurre cuando la persona ya pescó en la Bahía (probabilidad
2/3): con un pez menos allí, al PNJ le conviene el Manglar y guardar la carnada para el
Arrecife del turno siguiente. Si la persona no pescó, el PNJ sigue yendo a la Bahía.

Con carnada los dos hacen más puntos (5.02 y 3.95 contra 4.69 y 3.47 en el base) y el valor
inicial pasa de −0.1181 a −0.1059: la ventaja de la persona baja un poco.

## Conclusiones

- Las dos variantes reducen la ventaja de la persona sin quitársela; el mal tiempo la reduce
  más.
- El mal tiempo cambia sobre todo al PNJ: deja el Arrecife por la Bahía. La persona casi no
  cambia de zona.
- La carnada no se usa al abrir. Los dos la guardan para el Arrecife en el segundo turno, y
  el PNJ cambia su primera jugada al Manglar cuando la Bahía ya perdió un pez.
