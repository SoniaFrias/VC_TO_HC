'''
Universidad de La Laguna
Escuela Superior de Ingeniería y Tecnología
Grado en Ingeniería Informática
Asignatura: Complejidad Computacional
Curso: 4o
Autores: Candela, Saúl, Sonia, Javier, Ezequiel y Érika 
'''

from typing import Optional

from vertex_placement import VertexPlacement


class DotExporter:
    """Converts an undirected graph into the Graphviz DOT language.

    When placements are given, every vertex is pinned to a fixed position
    (rendered by the neato engine); otherwise Graphviz decides the layout.
    """

    def to_dot_text(
        self,
        graph_name: str,
        vertices: list[str],
        edges: list[tuple[str, str]],
        placements: Optional[dict[str, VertexPlacement]] = None,
    ) -> str:
        """Builds the DOT representation of an undirected graph.

        Args:
            graph_name: Identifier of the graph inside the DOT file.
            vertices: Names of the vertices.
            edges: Pairs of vertex names that form the edges.
            placements: Optional fixed placement of each vertex.

        Returns:
            The complete DOT source as a string.
        """
        placements = placements or {}
        lines = [f"graph {self._quote(graph_name)} {{"]
        lines.extend(self._global_attributes(bool(placements)))
        lines.extend(
            self._vertex_line(vertex, placements.get(vertex)) for vertex in vertices
        )
        lines.extend(
            f"  {self._quote(first)} -- {self._quote(second)};"
            for first, second in edges
        )
        lines.append("}")
        return "\n".join(lines) + "\n"

    def write(
        self,
        file_path: str,
        graph_name: str,
        vertices: list[str],
        edges: list[tuple[str, str]],
        placements: Optional[dict[str, VertexPlacement]] = None,
    ) -> None:
        """Writes the DOT representation of a graph into a file.

        Args:
            file_path: Path of the .dot file to create.
            graph_name: Identifier of the graph inside the DOT file.
            vertices: Names of the vertices.
            edges: Pairs of vertex names that form the edges.
            placements: Optional fixed placement of each vertex.
        """
        text = self.to_dot_text(graph_name, vertices, edges, placements)
        with open(file_path, "w", encoding="utf-8") as output_file:
            output_file.write(text)

    @staticmethod
    def _global_attributes(has_placements: bool) -> list[str]:
        """Returns the graph-wide attributes needed for fixed layouts.

        Args:
            has_placements: Whether the vertices have fixed positions.

        Returns:
            Lines of DOT source, empty when the layout is automatic.
        """
        if not has_placements:
            return []
        return [
            "  layout=neato;",
            "  splines=curved;",
            "  forcelabels=true;",
            '  node [shape=circle, style=filled, fillcolor="#d9d9d9",'
            " fixedsize=true, fontsize=10];",
            "  edge [penwidth=0.6];",
        ]

    def _vertex_line(
        self, vertex: str, placement: Optional[VertexPlacement]
    ) -> str:
        """Builds the DOT line that declares a vertex.

        Args:
            vertex: Name of the vertex.
            placement: Fixed placement of the vertex, if any.

        Returns:
            One line of DOT source.
        """
        if placement is None:
            return f"  {self._quote(vertex)};"
        attributes = (
            f'pos="{placement.x_position},{placement.y_position}!", '
            f"width={placement.diameter}, height={placement.diameter}, "
            f"label={self._quote(placement.inner_label)}, "
            f"xlabel={self._quote(placement.outer_label)}"
        )
        return f"  {self._quote(vertex)} [{attributes}];"

    @staticmethod
    def _quote(identifier: str) -> str:
        """Wraps an identifier in double quotes, escaping inner quotes.

        Args:
            identifier: Vertex, label or graph name.

        Returns:
            The identifier ready to be used in DOT source.
        """
        return '"' + identifier.replace('"', '\\"') + '"'
