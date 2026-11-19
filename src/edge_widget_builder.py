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
    PATH_LENGTH = 6
    CROSS_LINKS = ((3, 1), (6, 4))

    def _add_endpoint_path(
        self, circuit: HamiltonianCircuitInstance, edge_index: int, vertex: str
    ) -> None:
        for position in range(1, self.PATH_LENGTH + 1):
            circuit.add_vertex(self.vertex_name(vertex, edge_index, position))
        for position in range(1, self.PATH_LENGTH):
            circuit.add_edge(
                f"{vertex}_e{edge_index}_{position}",
                f"{vertex}_e{edge_index}_{position + 1}"
            )

    def _add_cross_edges(
        self,
        circuit: HamiltonianCircuitInstance,
        edge_index: int,
        first_vertex: str,
        second_vertex: str,
    ) -> None:
        for source_position, target_position in self.CROSS_LINKS:
            for source, target in (
                (first_vertex, second_vertex),
                (second_vertex, first_vertex),
            ):
                circuit.add_edge(
                    f"{source}_e{edge_index}_{source_position}",
                    f"{target}_e{edge_index}_{target_position}"
                )