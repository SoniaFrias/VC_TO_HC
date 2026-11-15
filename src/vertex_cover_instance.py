'''
Universidad de La Laguna
Escuela Superior de Ingeniería y Tecnología
Grado en Ingeniería Informática
Asignatura: Complejidad Computacional
Curso: 4º
Autores: Candela, Saúl, Sonia, Javier, Ezequiel y Érika 
'''

from dataclasses import dataclass
from typing import Any

@dataclass(frozen=True)
class VertexCoverInstance:
    """Instance of the Vertex Cover problem: an undirected graph and a size K."""
    vertices: list[str]
    edges: list[tuple[str, str]]
    cover_size: int

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "VertexCoverInstance":
        """Builds and validates an instance from a JSON-like dictionary.
        Args:
            data: Dictionary with the keys "vertices", "edges" and "k".
        Returns:
            The validated vertex cover instance.
        Raises:
            ValueError: If the dictionary does not describe a valid instance.
        """
        instance = cls(
            vertices=[str(vertex) for vertex in data["vertices"]],
            edges=[(str(first), str(second)) for first, second in data["edges"]],
            cover_size=int(data["k"]),
        )
        instance._validate()
        return instance

    def _validate(self) -> None:
        """Checks that the instance is well formed.
        Raises:
            ValueError: If an edge is invalid, there are no edges or K < 1.
        """
        if not self.edges:
            raise ValueError("The graph must contain at least one edge.")
        if self.cover_size < 1:
            raise ValueError("The cover size K must be at least 1.")
        for first, second in self.edges:
            if first == second:
                raise ValueError(f"Self-loops are not allowed: {first}.")
            if first not in self.vertices or second not in self.vertices:
                raise ValueError(f"Unknown vertex in edge ({first}, {second}).")

    def incident_edges(self, vertex: str) -> list[int]:
        """Returns the indexes of the edges incident to a vertex, in order.
        Args:
            vertex: Name of the vertex.
        Returns:
            Ordered list of indexes into the edge list.
        """
        return [
            edge_index
            for edge_index, edge in enumerate(self.edges)
            if vertex in edge
        ]

    def non_isolated_vertices(self) -> list[str]:
        """Returns the vertices that have at least one incident edge.

        Returns:
            Vertices with degree greater than zero, in input order.
        """
        return [vertex for vertex in self.vertices if self.incident_edges(vertex)]