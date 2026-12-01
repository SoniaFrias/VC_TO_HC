'''
Universidad de La Laguna
Escuela Superior de Ingeniería y Tecnología
Grado en Ingeniería Informática
Asignatura: Complejidad Computacional
Curso: 4o
Autores: Candela, Saúl, Sonia, Javier, Ezequiel y Érika 
'''

from edge_widget_builder import EdgeWidgetBuilder
from vertex_cover_instance import VertexCoverInstance
from vertex_placement import VertexPlacement


class CircuitLayout:
    """Computes a textbook-style drawing of the reduced graph.

    Edge widgets are placed side by side in a row, each one made of two
    vertical columns of six vertices. Selector vertices are placed above
    the widgets at different heights.
    """

    WIDGET_SPACING = 3.0
    COLUMN_SPACING = 1.0
    ROW_SPACING = 0.4
    SELECTOR_DIAMETER = 0.4
    SELECTOR_BASE_HEIGHT = 3.0
    SELECTOR_HEIGHT_STEP = 1.0

    def compute(
        self, instance: VertexCoverInstance, circuit_vertices: list[str]
    ) -> dict[str, VertexPlacement]:
        """Computes the placement of every vertex of the reduced graph.

        Args:
            instance: Original vertex cover instance.
            circuit_vertices: Vertex names of the reduced graph.

        Returns:
            Dictionary that maps each vertex name to its placement.
        """
        placements: dict[str, VertexPlacement] = {}
        for edge_index, (first, second) in enumerate(instance.edges):
            placements.update(self._widget_placements(edge_index, first, second))
        selectors = [name for name in circuit_vertices if name not in placements]
        width = len(instance.edges) * self.WIDGET_SPACING
        placements.update(self._selector_placements(selectors, width))
        return placements

    def _widget_placements(
        self, edge_index: int, first_vertex: str, second_vertex: str
    ) -> dict[str, VertexPlacement]:
        """Places the 12 vertices of one edge widget in two columns.

        Args:
            edge_index: Index of the edge in the original graph.
            first_vertex: First endpoint of the edge (left column).
            second_vertex: Second endpoint of the edge (right column).

        Returns:
            Placements of the widget vertices. Only the first and last
            vertex of each column receive an outer label.
        """
        placements = {}
        endpoints = ((first_vertex, second_vertex), (second_vertex, first_vertex))
        for column, (vertex, other_vertex) in enumerate(endpoints):
            for position in range(1, EdgeWidgetBuilder.PATH_LENGTH + 1):
                is_corner = position in (1, EdgeWidgetBuilder.PATH_LENGTH)
                name = EdgeWidgetBuilder.vertex_name(vertex, edge_index, position)
                placements[name] = VertexPlacement(
                    x_position=edge_index * self.WIDGET_SPACING
                    + column * self.COLUMN_SPACING,
                    y_position=(EdgeWidgetBuilder.PATH_LENGTH - position)
                    * self.ROW_SPACING,
                    outer_label=f"[{vertex},{other_vertex},{position}]"
                    if is_corner
                    else "",
                )
        return placements

    def _selector_placements(
        self, selectors: list[str], total_width: float
    ) -> dict[str, VertexPlacement]:
        """Spreads the selectors above the widgets at staggered heights.

        Args:
            selectors: Names of the selector vertices.
            total_width: Horizontal space occupied by all the widgets.

        Returns:
            Placements of the selector vertices.
        """
        placements = {}
        for index, name in enumerate(selectors):
            placements[name] = VertexPlacement(
                x_position=total_width * (index + 1) / (len(selectors) + 1),
                y_position=self.SELECTOR_BASE_HEIGHT
                + (len(selectors) - index) * self.SELECTOR_HEIGHT_STEP,
                diameter=self.SELECTOR_DIAMETER,
                inner_label=f"s{index + 1}",
            )
        return placements
