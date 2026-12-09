<!--
Universidad de La Laguna
Escuela Superior de Ingeniería y Tecnología
Grado en Ingeniería Informática
Asignatura: Complejidad Computacional
Curso: 4o
Autores: Candela, Saúl, Sonia, Javier, Ezequiel y Érika 
-->

# Reducción de Vertex Cover a Hamiltonian Circuit

Programa en Python que transforma una instancia del problema **Vertex Cover**
(recubrimiento de vértices) en la instancia equivalente del problema
**Hamiltonian Circuit** (circuito hamiltoniano) mediante una reducción
polinomial. La entrada y la salida son ficheros JSON, y el resultado se puede
exportar a Graphviz (`.dot`) para visualizarlo.

## Requisitos

- Python 3.9 o superior (solo se usa la biblioteca estándar).
- Graphviz (opcional), solo para generar imágenes a partir de los `.dot`.

## Uso

```bash
python main.py <entrada.json> [-o salida.json] [-d reducido.dot] [-i original.dot]
```

| Opción | Descripción |
|---|---|
| `entrada.json` | Instancia de Vertex Cover (obligatorio). |
| `-o`, `--output_path` | Guarda la instancia de Hamiltonian Circuit en JSON. Si se omite, se imprime por pantalla. |
| `-d`, `--dot_path` | Genera el `.dot` del grafo reducido (circuito hamiltoniano). |
| `-i`, `--input_dot_path` | Genera el `.dot` del grafo original (vertex cover). |

Ejemplo completo:

```bash
python main.py examples/triangle_yes.json -o salida.json -d reducido.dot -i original.dot
dot -Tpng reducido.dot -o reducido.png
```

Para grafos grandes, `neato` o `sfdp` suelen dar mejor disposición que `dot`.

## Formato de los ficheros

**Entrada** (Vertex Cover): un grafo no dirigido y un entero `k`.

```json
{
  "vertices": ["a", "b", "c"],
  "edges": [["a", "b"], ["b", "c"], ["a", "c"]],
  "k": 2
}
```

La pregunta es: ¿existe un conjunto de como máximo `k` vértices que toque
todas las aristas? Condiciones de validez: al menos una arista, `k >= 1`, sin
bucles y con todas las aristas entre vértices declarados. Si no se cumplen, el
programa lanza un `ValueError`.

**Salida** (Hamiltonian Circuit): un grafo no dirigido.

```json
{
  "vertices": ["selector_1", "a_e0_1", "..."],
  "edges": [["a_e0_1", "a_e0_2"], "..."]
}
```

La pregunta es: ¿tiene el grafo un circuito que visite cada vértice
exactamente una vez?

## Descripción de la reducción

Se usa la construcción clásica de Garey y Johnson. El libro de Sipser
(*Introduction to the Theory of Computation*, 3.ª ed.) prueba la
NP-completitud de Hamiltonian Path desde 3SAT, pero no incluye esta reducción
concreta. El grafo resultante `G'` se construye así:

1. **Selectores.** Se crean `k` vértices `selector_1 ... selector_k`. Cada uno
   elegirá un vértice del recubrimiento.
2. **Gadget por arista.** Cada arista `{u, v}` (con índice `e`) se sustituye
   por 12 vértices: `u_e{e}_1 ... u_e{e}_6` y `v_e{e}_1 ... v_e{e}_6`.
   - Dos caminos de seis vértices, uno por extremo.
   - Cuatro aristas cruzadas: `(u,3)-(v,1)`, `(v,3)-(u,1)`, `(u,6)-(v,4)`,
     `(v,6)-(u,4)`.

   Un circuito hamiltoniano solo puede atravesar el gadget de tres formas, que
   se corresponden con cubrir la arista con `u`, con `v` o con ambos.
3. **Cadena por vértice.** Para cada vértice `u`, se enlazan los gadgets de
   sus aristas incidentes en el orden de entrada: el vértice `(u, e_j, 6)` se
   une con `(u, e_(j+1), 1)`.
4. **Conexión con selectores.** Cada selector se une al inicio y al final de
   la cadena de cada vértice.

`G'` tiene un circuito hamiltoniano si y solo si `G` tiene un recubrimiento de
tamaño como máximo `k`. El tamaño de `G'` es polinomial: `12·|E| + k` vértices
y `O(|E| + k·|V|)` aristas.

**Casos especiales:** los vértices aislados no se incluyen en la salida. Si
`k` es mayor que el número de vértices con alguna arista, se usa ese número
como `k` efectivo. La respuesta no cambia, porque en ese caso siempre existe
recubrimiento.

## Nombres de los vértices de salida

- `selector_N`: vértice selector número `N`.
- `<vértice>_e<índice>_<posición>`: vértice del gadget de la arista número
  `<índice>` (empezando en 0) que pertenece al vértice original `<vértice>`,
  con posición de 1 a 6. Por ejemplo, `a_e0_3` es la posición 3 del camino de
  `a` en el gadget de la primera arista.

## Estructura del proyecto

| Fichero | Responsabilidad |
|---|---|
| `main.py` | Aplicación de línea de comandos (`ReductionCommandLine`). |
| `reduction.py` | Interfaz abstracta `Reduction`. |
| `vertex_cover_to_hamiltonian_circuit.py` | Reducción concreta. |
| `edge_widget_builder.py` | Construcción del gadget de 12 vértices de cada arista. |
| `vertex_cover_instance.py` | Instancia de entrada, con validación. |
| `hamiltonian_circuit_instance.py` | Instancia de salida. |
| `dot_exporter.py` | Exportación a Graphviz. |
| `json_file_handler.py` | Lectura y escritura de JSON. |
| `examples/` | Entradas de ejemplo. |
| `dot_output/` | Salidas generadas para los ejemplos (JSON y `.dot`). |

Cada clase tiene una única responsabilidad. `main.py` depende de la
abstracción `Reduction` y no de la reducción concreta, y las dependencias se
inyectan por constructor. Así se puede añadir otra reducción sin modificar el
resto del código.

## Ejemplos

| Fichero | Grafo | `k` | ¿Hay recubrimiento? |
|---|---|---|---|
| `triangle_yes.json` | Triángulo | 2 | Sí |
| `triangle_no.json` | Triángulo | 1 | No |
| `path_yes.json` | Camino 1-2-3-4 | 2 | Sí, `{2, 3}` |
| `single_edge_yes.json` | Una arista | 1 | Sí |

La reducción se ha comprobado por fuerza bruta con 60 grafos aleatorios
pequeños, comparando la existencia de recubrimiento en la entrada con la de
circuito hamiltoniano en la salida, sin ninguna discrepancia.