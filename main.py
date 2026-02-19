class Estudiante:
    def __init__(self, nombre: str, identificacion: str):
        self.nombre = nombre
        self.identificacion = identificacion
        self.calificaciones = []

    def agregar_calificacion(self, nota: float):

        if 0 <= nota <= 10:

            self.calificaciones.append(float(nota))
        else:
            print("Nota invalida")

    def calcular_promedio(self):

        if len(self.calificaciones) == 0:

            print("No hay calificaciones")

        else:

            return sum(self.calificaciones) / len(self.calificaciones) # se suma las notas con sum, y se divide por la cantidad de notas que hay con el len, entonces si hay 3 notas, len identifica que son 3 notas, y esas 3 notas con el sum se suman.

class Curso:
    def __init__(self, nombre: str):
        self.nombre = nombre
        self.estudiantes = []

    def agregar_estudiante(self, estudiante: Estudiante):
        self.estudiantes.append(estudiante)

    def listar_estudiantes(self):
        print(f"Estudiantes inscritos: {self.estudiantes}")