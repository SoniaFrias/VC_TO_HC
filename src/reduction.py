'''
Universidad de La Laguna
Escuela Superior de Ingeniería y Tecnología
Grado en Ingeniería Informática
Asignatura: Complejidad Computacional
Curso: 4o
Autores: Candela, Saúl, Sonia, Javier, Ezequiel y Érika 
'''

from abc import ABC, abstractmethod

from hamiltonian_circuit_instance import HamiltonianCircuitInstance
from vertex_cover_instance import VertexCoverInstance


class Reduction(ABC):
    """Abstraction of a polynomial reduction between two problems."""

    @abstractmethod
    def reduce(self, instance: VertexCoverInstance) -> HamiltonianCircuitInstance:
        """Transforms an instance of the source problem into the target one.

        Args:
            instance: Instance of the source problem.

        Returns:
            The equivalent instance of the target problem.
        """
