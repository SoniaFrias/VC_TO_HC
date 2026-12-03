# Reducción de Vertex Cover a Hamiltonian Circuit

Programa desarrollado en Python que realiza una reducción polinomial del problema **Vertex Cover** al problema **Hamiltonian Circuit**.

El programa recibe una instancia de Vertex Cover y genera una instancia equivalente de Hamiltonian Circuit, permitiendo guardar los resultados en formato JSON y visualizar los grafos mediante Graphviz.

## Requisitos

- Python 3.9 o superior.
- Graphviz (opcional), para visualizar los grafos generados.

## Uso

Para ejecutar el programa:

    python main.py <entrada.json> [-o salida.json] [-d reducido.dot] [-i original.dot]

Donde:

- `entrada.json`: fichero JSON con la instancia de Vertex Cover.
- `-o`: ruta donde guardar el resultado en formato JSON.
- `-d`: ruta donde guardar el grafo reducido en formato `.dot`.
- `-i`: ruta donde guardar el grafo original en formato `.dot`.

## Formato de entrada

El programa recibe un grafo no dirigido y un valor entero `k`, que representa el tamaño máximo del recubrimiento de vértices que se busca.

Ejemplo:

    {
      "vertices": ["a", "b", "c"],
      "edges": [["a", "b"], ["b", "c"], ["a", "c"]],
      "k": 2
    }

## Reducción

La reducción transforma el grafo original de Vertex Cover en un nuevo grafo para el problema Hamiltonian Circuit.

Para ello, se construyen una serie de gadgets asociados a las aristas del grafo original y se añaden vértices selectores que permiten representar la elección de los vértices que forman parte del recubrimiento.

El objetivo es que exista un circuito hamiltoniano en el grafo resultante si y solo si existe un recubrimiento de vértices de tamaño como máximo `k` en el grafo original.

## Estructura del proyecto

El proyecto se organiza en diferentes módulos Python, separando la lógica de la reducción, la gestión de las instancias, la lectura y escritura de ficheros y la exportación de grafos.