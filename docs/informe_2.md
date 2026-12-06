# Informe II: experimentos y conclusiones

Los valores van desde el punto de vista del PNJ (MAX): +1 si gana, 0 si empata y −1 si pierde.
Un valor negativo favorece a la persona. Todos los experimentos usan la semilla 2026 y se
repiten con los comandos del README; el detalle de cada uno está en `docs/experimento1.md` a
`docs/experimento4.md`.

## 5. Experimento 1: valor inicial y primeras acciones

| Juego | Valor inicial exacto | Decimal | Mejor apertura de la persona | Nodos |
| --- | ---: | ---: | --- | ---: |
| Base | −17/144 | −0.1181 | Bahía + anzuelo | 56 870 |
| Mal tiempo | −4999/55296 | −0.0904 | Bahía + anzuelo | 134 511 |
| Carnada | −61/576 | −0.1059 | Bahía + anzuelo | 249 586 |

La persona tiene una ventaja pequeña en los tres juegos, y solo si abre bien: Bahía + anzuelo
es la única apertura con valor negativo (en carnada también lo es Bahía + anzuelo con carnada,
−0.0801). Abrir con la red en la Bahía vale 0.0079 en el base, aunque saca más peces en
promedio (1.5 contra 1.33), porque la red se puede usar una sola vez y el valor cuenta lo que se
pierde al gastarla. En las partidas del experimento 2, la persona la usa en el Arrecife en su
segundo turno en el 83% de las partidas. Quedarse en el puerto es la peor apertura (0.59 en el base): pierde uno de los
tres turnos.

## 6. Experimento 2: minimax contra minimax y caché

| Juego | Promedio de 10 000 partidas | Valor inicial | Diferencia en errores estándar |
| --- | ---: | ---: | ---: |
| Base | −0.1340 | −0.1181 | 1.6 |
| Mal tiempo | −0.0794 | −0.0904 | 1.1 |
| Carnada | −0.0910 | −0.1059 | 1.5 |

Cuando los dos juegan con minimax, el resultado promedio coincide con el valor inicial dentro
de dos errores estándar en los tres juegos. Es la comprobación más directa de que los nodos de
azar están bien: si alguna probabilidad estuviera mal, el valor calculado se alejaría del
resultado de las partidas.

El caché de estados no cambia ningún valor y reduce los nodos 12.5 veces en el base (de 708 967
a 56 871), 14.0 en mal tiempo y 18.9 en carnada. Sin caché, la carnada tarda 24 s en calcular
el estado inicial; con caché, 2.6 s. Con seis turnos el árbol se recorre completo y no hace
falta cortar la búsqueda.

## 7. Experimento 3: tres PNJ contra dos personas simuladas

Promedio del PNJ en 1 000 partidas por combinación (error estándar de cerca de 0.03):

| PNJ | Persona | Base | Mal tiempo | Carnada |
| --- | --- | ---: | ---: | ---: |
| minimax | azar | +0.520 | +0.487 | +0.524 |
| minimax | voraz | +0.085 | +0.008 | −0.020 |
| voraz | azar | +0.440 | +0.431 | +0.421 |
| voraz | voraz | −0.189 | −0.047 | −0.380 |
| azar | azar | −0.038 | −0.033 | −0.026 |
| azar | voraz | −0.487 | −0.483 | −0.502 |

Minimax es el mejor PNJ contra las dos personas en los tres juegos. Contra la persona voraz la
diferencia con el PNJ voraz es grande (+0.085 contra −0.189 en el base y −0.020 contra −0.380
en carnada); contra la persona al azar es pequeña. El PNJ voraz hace más puntos que minimax
contra la persona al azar (4.43 contra 4.13 en el base) y aun así gana menos: busca puntos en
este turno, y minimax busca terminar adelante, que es lo que cuenta.

Los seis promedios de minimax quedan por encima del valor inicial de su juego. Minimax supone
una persona que juega lo mejor posible; contra cualquier otra persona solo puede irle igual o
mejor en promedio.

## 8. Experimento 4: juego base contra las variantes

Minimax contra minimax, 10 000 partidas por juego. Turnos del PNJ en cada zona:

| Juego | Manglar | Bahía | Arrecife | Mar abierto | Puerto |
| --- | ---: | ---: | ---: | ---: | ---: |
| Base | 2.4% | 39.2% | 53.9% | 4.5% | 0.0% |
| Mal tiempo | 1.2% | 68.9% | 24.8% | 2.6% | 2.5% |
| Carnada | 25.4% | 17.3% | 53.0% | 4.3% | 0.0% |

**Mal tiempo.** El valor inicial sube de −0.1181 a −0.0904 y los empates pasan de 118 a 648: las
tormentas quitan puntos a los dos y las partidas quedan más cerca. El PNJ evita las zonas con
tormenta: en el segundo turno va al Arrecife el 37.7% de las veces, contra el 91.9% del base, y
se queda en la Bahía. La persona casi no cambia (45.0% de sus turnos en el Arrecife, contra
46.1% en el base) y deja el Mar abierto (de 5.5% a 2.4%).

**Carnada.** El valor inicial pasa a −0.1059 y los dos hacen más puntos (persona 5.02 y PNJ 3.95,
contra 4.69 y 3.47 en el base). La persona gasta la carnada en el 96.1% de las partidas y el PNJ
en el 76.3%, casi siempre en el Arrecife (85.0% y 92.8% de las veces) y en el segundo turno
(75.8% y 77.7%); nunca en el primero. En el Arrecife cada pez vale 3 puntos, y por eso subir la
probabilidad de captura de 1/2 a 2/3 rinde más allí.

El cambio más visible está en el primer turno del PNJ. En el base siempre va a la Bahía; con
carnada va al Manglar el 66.3% de las veces. Pasa cuando la persona ya sacó un pez de la Bahía
(probabilidad 2/3): el PNJ deja la Bahía y guarda la carnada para el Arrecife.

## 9. Conclusiones

- En los tres juegos la persona, que juega primero, tiene una ventaja pequeña si abre con
  Bahía + anzuelo. Con cualquier otra apertura la ventaja pasa al PNJ.
- El cálculo es correcto: el promedio de 10 000 partidas de minimax contra minimax coincide con
  el valor exacto del estado inicial, y el árbol de los dos últimos turnos hecho a mano
  (sección 4) da el mismo 5/18 que el programa.
- Minimax maximiza la utilidad esperada, no los puntos. Por eso supera al PNJ voraz aunque haga
  menos puntos, y por eso no gasta la red ni la carnada al abrir: las guarda para el Arrecife, donde
  cada pez vale 3.
- Las dos variantes acercan el juego al empate. El mal tiempo lo hace quitando puntos y cambia
  sobre todo la ruta del PNJ, que deja el Arrecife; la carnada da más puntos a los dos y cambia
  su primera jugada.
- El caché hace práctica la búsqueda completa: el juego más grande, carnada, pasa de 4.7 millones
  de nodos a 250 mil.

## 10. Código e instrucciones

El código está en el repositorio, sin librerías externas; basta Python 3. Desde la raíz:

| Qué | Comando |
| --- | --- |
| Jugar contra el PNJ | `python3 consola.py` |
| Pruebas | `python3 -m unittest` |
| Experimentos 1 a 4 | `python3 -m experimentos.valor_inicial`, `minimax_vs_minimax`, `tres_pnj`, `comparar_variante` |
| Caché | `python3 -m experimentos.medir_cache` |

`juego/` tiene las reglas y las dos variantes; `ia/` tiene minimax, la decisión del PNJ y los
jugadores simulados; `experimentos/` y `docs/` tienen los experimentos y sus resultados.
