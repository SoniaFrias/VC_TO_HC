'''
Universidad de La Laguna
Escuela Superior de Ingeniería y Tecnología
Grado en Ingeniería Informática
Asignatura: Complejidad Computacional
Curso: 4o
Autores: Candela, Saúl, Sonia, Javier, Ezequiel y Érika 
'''

from dataclasses import dataclass


@dataclass(frozen=True)
class VertexPlacement:
    """Fixed position and appearance of a vertex in a drawing."""

    x_position: float
    y_position: float
    diameter: float = 0.18
    inner_label: str = ""
    outer_label: str = ""
