from servicio import Servicio

class ReservaSala(Servicio):

    def __init__(self, nombre, horas):
        super().__init__(nombre)
        self.horas = horas

    def calcular_costo(self):
        return self.horas * 10000
        