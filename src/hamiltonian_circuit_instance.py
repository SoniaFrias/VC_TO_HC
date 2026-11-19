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
    def __init__(self) -> None:
        self._vertices: list[str] = []
        self._edges: list[tuple[str, str]] = []

    @property
    def vertices(self) -> list[str]:
        return self._vertices

    @property
    def edges(self) -> list[tuple[str, str]]:
        return self._edges

    def add_vertex(self, name: str) -> None:
        self._vertices.append(name)

    def add_edge(self, first_vertex: str, second_vertex: str) -> None:
        self._edges.append((first_vertex, second_vertex))