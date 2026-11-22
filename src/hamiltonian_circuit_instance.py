'''
Universidad de La Laguna
Escuela Superior de Ingeniería y Tecnología
Grado en Ingeniería Informática
Asignatura: Complejidad Computacional
Curso: 4o
Autores: Candela, Saúl, Sonia, Javier, Ezequiel y Érika 
'''
from typing import Any

class HamiltonianCircuitInstance:
    """Instance of the Hamiltonian Circuit problem: an undirected graph."""

    def __init__(self) -> None:
        """Creates an empty graph."""
        self._vertices: list[str] = []
        self._edges: list[tuple[str, str]] = []

    @property
    def vertices(self) -> list[str]:
        """Returns the vertex names of the graph."""
        return self._vertices

    @property
    def edges(self) -> list[tuple[str, str]]:
        """Returns the edges of the graph as pairs of vertex names."""
        return self._edges

    def add_vertex(self, name: str) -> None:
        """Adds a vertex to the graph.

        Args:
            name: Unique name of the new vertex.
        """
        self._vertices.append(name)

    def add_edge(self, first_vertex: str, second_vertex: str) -> None:
        """Adds an undirected edge between two existing vertices.

        Args:
            first_vertex: Name of one endpoint.
            second_vertex: Name of the other endpoint.
        """
        self._edges.append((first_vertex, second_vertex))

    def to_dict(self) -> dict[str, Any]:
        """Converts the graph into a JSON-serializable dictionary.

        Returns:
            Dictionary with the keys "vertices" and "edges".
        """
        return {
            "vertices": self._vertices,
            "edges": [list(edge) for edge in self._edges],
        }