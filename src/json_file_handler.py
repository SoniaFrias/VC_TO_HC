'''
Universidad de La Laguna
Escuela Superior de Ingeniería y Tecnología
Grado en Ingeniería Informática
Asignatura: Complejidad Computacional
Curso: 4o
Autores: Candela, Saúl, Sonia, Javier, Ezequiel y Érika 
'''

import json
from typing import Any


class JsonFileHandler:
    """Reads and writes JSON documents from and to the file system."""

    @staticmethod
    def read(file_path: str) -> dict[str, Any]:
        """Reads a JSON file and returns its content.

        Args:
            file_path: Path of the JSON file to read.

        Returns:
            The parsed JSON document as a dictionary.
        """
        with open(file_path, "r", encoding="utf-8") as input_file:
            return json.load(input_file)

    @staticmethod
    def write(file_path: str, content: dict[str, Any]) -> None:
        """Writes a dictionary into a JSON file.

        Args:
            file_path: Path of the JSON file to create.
            content: Dictionary to serialize.
        """
        with open(file_path, "w", encoding="utf-8") as output_file:
            json.dump(content, output_file, indent=2, ensure_ascii=False)
