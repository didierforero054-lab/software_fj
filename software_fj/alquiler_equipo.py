from servicio import Servicio

class AlquilerEquipo(Servicio):

    def __init__(self, nombre, horas, cantidad_equipos):
        super().__init__(nombre)
        self.horas = horas
        self.cantidad_equipos = cantidad_equipos

    def calcular_costo(self):
        return self.horas * self.cantidad_equipos * 5000
        