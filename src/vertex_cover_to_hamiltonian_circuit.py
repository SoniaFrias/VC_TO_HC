'''
Universidad de La Laguna
Escuela Superior de Ingeniería y Tecnología
Grado en Ingeniería Informática
Asignatura: Complejidad Computacional
Curso: 4o
Autores: Candela, Saúl, Sonia, Javier, Ezequiel y Érika 
'''

from edge_widget_builder import EdgeWidgetBuilder
from hamiltonian_circuit_instance import HamiltonianCircuitInstance
from reduction import Reduction
from vertex_cover_instance import VertexCoverInstance


class VertexCoverToHamiltonianCircuit(Reduction):
    """Polynomial reduction from Vertex Cover to Hamiltonian Circuit.

    The output graph has K selector vertices, one widget per edge and, for
    every vertex, a chain linking the widgets of its incident edges. Each
    selector is joined to the start and end of every chain. The graph has
    a Hamiltonian circuit if and only if the input graph has a vertex cover
    of size at most K.
    """

    def __init__(self, widget_builder: EdgeWidgetBuilder = None) -> None:
        """Creates the reduction.

        Args:
            widget_builder: Builder of edge widgets. A default one is used
                when it is not provided.
        """
        self._widget_builder = widget_builder or EdgeWidgetBuilder()

    def reduce(self, instance: VertexCoverInstance) -> HamiltonianCircuitInstance:
        """Applies the reduction.

        Args:
            instance: Vertex cover instance to transform.

        Returns:
            The equivalent Hamiltonian circuit instance.
        """
        circuit = HamiltonianCircuitInstance()
        active_vertices = instance.non_isolated_vertices()
        selector_count = min(instance.cover_size, len(active_vertices))
        selectors = self._add_selectors(circuit, selector_count)
        for edge_index, (first, second) in enumerate(instance.edges):
            self._widget_builder.add_widget(circuit, edge_index, first, second)
        for vertex in active_vertices:
            incident_edges = instance.incident_edges(vertex)
            self._add_vertex_chain(circuit, vertex, incident_edges)
            self._connect_selectors(circuit, selectors, vertex, incident_edges)
        return circuit

    @staticmethod
    def _add_selectors(
        circuit: HamiltonianCircuitInstance, selector_count: int
    ) -> list[str]:
        """Adds the selector vertices that choose the cover vertices.

        Args:
            circuit: Output graph being built.
            selector_count: Number of selectors to create.

        Returns:
            Names of the created selector vertices.
        """
        selectors = [f"selector_{number}" for number in range(1, selector_count + 1)]
        for selector in selectors:
            circuit.add_vertex(selector)
        return selectors

    def _add_vertex_chain(
        self,
        circuit: HamiltonianCircuitInstance,
        vertex: str,
        incident_edges: list[int],
    ) -> None:
        """Links consecutive widgets of the edges incident to a vertex.

        Args:
            circuit: Output graph being built.
            vertex: Vertex whose chain is created.
            incident_edges: Ordered indexes of its incident edges.
        """
        path_end = EdgeWidgetBuilder.PATH_LENGTH
        for current_edge, next_edge in zip(incident_edges, incident_edges[1:]):
            circuit.add_edge(
                EdgeWidgetBuilder.vertex_name(vertex, current_edge, path_end),
                EdgeWidgetBuilder.vertex_name(vertex, next_edge, 1),
            )

    def _connect_selectors(
        self,
        circuit: HamiltonianCircuitInstance,
        selectors: list[str],
        vertex: str,
        incident_edges: list[int],
    ) -> None:
        """Joins every selector to both ends of the chain of a vertex.

        Args:
            circuit: Output graph being built.
            selectors: Names of the selector vertices.
            vertex: Vertex whose chain is connected.
            incident_edges: Ordered indexes of its incident edges.
        """
        chain_start = EdgeWidgetBuilder.vertex_name(vertex, incident_edges[0], 1)
        chain_end = EdgeWidgetBuilder.vertex_name(
            vertex, incident_edges[-1], EdgeWidgetBuilder.PATH_LENGTH
        )
        for selector in selectors:
            circuit.add_edge(selector, chain_start)
            circuit.add_edge(selector, chain_end)
