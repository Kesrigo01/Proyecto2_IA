# Pesca en el Pacífico

Juego para dos lanchas, una persona contra un PNJ, que decide con **minimax con decisiones
aleatorias** (expectiminimax). Proyecto de Introducción a la Inteligencia Artificial,
Universidad del Valle. Incluye el juego base y las variantes carnada y mal tiempo.

## Requisitos

Python 3 (probado con 3.14). No usa librerías externas. Todos los comandos se ejecutan desde la raíz
del repositorio.

```
git clone https://github.com/Kesrigo01/Proyecto2_IA.git
cd Proyecto2_IA
```

## Jugar

```
python3 consola.py
```

Se elige el juego y la semilla (Enter para una al azar); después, el número de cada acción. La
misma semilla y las mismas acciones repiten la partida. En su turno, el PNJ muestra el valor
de cada acción, los nodos recorridos y el tiempo.

## Pruebas

```
python3 -m unittest
```

## Experimentos

| Experimento | Comando | Resultados |
| --- | --- | --- |
| 1. Valor inicial y primeras acciones | `python3 -m experimentos.valor_inicial` | `docs/experimento1.md` |
| 2. Minimax contra minimax | `python3 -m experimentos.minimax_vs_minimax [partidas] [semilla]` | `docs/experimento2.md` |
| 3. Tres PNJ contra dos personas | `python3 -m experimentos.tres_pnj [partidas] [semilla]` | `docs/experimento3.md` |
| 4. Base contra las variantes | `python3 -m experimentos.comparar_variante [partidas] [semilla]` | `docs/experimento4.md` |
| Nodos y tiempo con y sin caché | `python3 -m experimentos.medir_cache` | `docs/experimento2.md` |

La semilla por defecto es 2026. Las partidas por defecto son 10 000 (experimentos 2 y 4) y
1 000 por combinación (experimento 3). `medir_cache` tarda cerca de 45 segundos. Todos los experimentos
cubren los tres juegos.

## Estructura

| Carpeta | Contenido |
| --- | --- |
| `juego/` | reglas: mapa, estado, acciones, pesca, variantes; no conoce la IA ni la interfaz |
| `ia/` | minimax, decisión del PNJ y jugadores simulados; usa la interfaz `Juego` |
| `consola.py` | interfaz |
| `experimentos/` | experimentos 1 a 4 y medición del caché |
| `pruebas/` | pruebas unitarias |
| `docs/` | informe (`informe.pdf`, a partir de `informe_1.md` e `informe_2.md`), resultados y una partida de ejemplo |

`ia/minimax.py` es el mismo en los tres juegos: solo cambian las reglas.

## Regla de desempate

Si varias acciones tienen el mismo valor, se elige la primera en el orden fijo de las acciones
legales: quedarse antes que moverse; luego las zonas vecinas por número; y en cada destino,
anzuelo, anzuelo con carnada y red. Está en `ia/decision.py`.
