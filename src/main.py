'''
Universidad de La Laguna
Escuela Superior de Ingeniería y Tecnología
Grado en Ingeniería Informática
Asignatura: Complejidad Computacional
Curso: 4o
Autores: Candela, Saúl, Sonia, Javier, Ezequiel y Érika 
'''

import json
from vertex_cover_instance import VertexCoverInstance

with open("../instances/triangle_yes.json") as f:
    data = json.load(f)
