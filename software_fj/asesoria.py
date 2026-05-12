from servicio import Servicio

class Asesoria(Servicio):

    def __init__(self, nombre, horas, nivel):
        super().__init__(nombre)
        self.horas = horas
        self.nivel = nivel

    def calcular_costo(self):

        if self.nivel == "basico":
            return self.horas * 8000

        elif self.nivel == "medio":
            return self.horas * 15000

        else:
            return self.horas * 25000
            