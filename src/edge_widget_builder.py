'''
Universidad de La Laguna
Escuela Superior de Ingeniería y Tecnología
Grado en Ingeniería Informática
Asignatura: Complejidad Computacional
Curso: 4º
Autores: Candela, Saúl, Sonia, Javier, Ezequiel y Érika 
'''

from hamiltonian_circuit_instance import HamiltonianCircuitInstance

class EdgeWidgetBuilder:
    """Builds the 12-vertex "cover testing" widget of an edge.

    For an edge {u, v} the widget has the vertices (u, 1..6) and (v, 1..6).
    A Hamiltonian circuit can cross it in exactly three ways, which
    correspond to covering the edge with u, with v or with both.
    """

    PATH_LENGTH = 6
    CROSS_LINKS = ((3, 1), (6, 4))

    @staticmethod
    def vertex_name(vertex: str, edge_index: int, position: int) -> str:
        """Builds the name of a widget vertex.

        Args:
            vertex: Original vertex the widget vertex belongs to.
            edge_index: Index of the edge the widget represents.
            position: Position (1 to 6) inside the widget path.

        Returns:
            The unique name of the widget vertex.
        """
        return f"{vertex}_e{edge_index}_{position}"

    def add_widget(
        self,
        circuit: HamiltonianCircuitInstance,
        edge_index: int,
        first_vertex: str,
        second_vertex: str,
    ) -> None:
        """Adds the complete widget of an edge to the output graph.

        Args:
            circuit: Output graph being built.
            edge_index: Index of the edge in the original graph.
            first_vertex: First endpoint of the original edge.
            second_vertex: Second endpoint of the original edge.
        """
        for endpoint in (first_vertex, second_vertex):
            self._add_endpoint_path(circuit, edge_index, endpoint)
        self._add_cross_edges(circuit, edge_index, first_vertex, second_vertex)

    def _add_endpoint_path(
        self, circuit: HamiltonianCircuitInstance, edge_index: int, vertex: str
    ) -> None:
        """Adds the six-vertex path that belongs to one endpoint.

        Args:
            circuit: Output graph being built.
            edge_index: Index of the edge in the original graph.
            vertex: Endpoint whose path is created.
        """
        for position in range(1, self.PATH_LENGTH + 1):
            circuit.add_vertex(self.vertex_name(vertex, edge_index, position))
        for position in range(1, self.PATH_LENGTH):
            circuit.add_edge(
                self.vertex_name(vertex, edge_index, position),
                self.vertex_name(vertex, edge_index, position + 1),
            )

    def _add_cross_edges(
        self,
        circuit: HamiltonianCircuitInstance,
        edge_index: int,
        first_vertex: str,
        second_vertex: str,
    ) -> None:
        """Adds the four edges that link the two paths of the widget.

        Args:
            circuit: Output graph being built.
            edge_index: Index of the edge in the original graph.
            first_vertex: First endpoint of the original edge.
            second_vertex: Second endpoint of the original edge.
        """
        for source_position, target_position in self.CROSS_LINKS:
            for source, target in (
                (first_vertex, second_vertex),
                (second_vertex, first_vertex),
            ):
                circuit.add_edge(
                    self.vertex_name(source, edge_index, source_position),
                    self.vertex_name(target, edge_index, target_position),
                )