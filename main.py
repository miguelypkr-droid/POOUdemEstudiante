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
    def calcular_promedio(self, ):

class Curso:
    def __init__(self, nombre: str):
        self.nombre = nombre
        self.estudiantes = []

    def agregar_estudiante(self, estudiante: Estudiante):
        self.estudiantes.append(estudiante)

    def listar_estudiantes(self):
        print(f"Estudiantes inscritos: {self.estudiantes}")