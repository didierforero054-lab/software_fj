from utils import escribir_log

class Reserva:

    def __init__(self, cliente, servicio, duracion):

        if cliente is None:
            raise ValueError("Cliente invalido")

        if servicio is None or servicio == "":
            raise ValueError("Servicio invalido")

        if duracion <= 0:
            raise ValueError("Duracion invalida")

        self.cliente = cliente
        self.servicio = servicio
        self.duracion = duracion
        self.estado = "pendiente"

    def confirmar(self):

        try:
            self.estado = "confirmada"

            escribir_log(
                f"RESERVA CONFIRMADA | Cliente: {self.cliente.nombre} | Servicio: {self.servicio.nombre}"
            )

        except Exception as e:
            escribir_log(f"ERROR al confirmar reserva: {e}")

        else:
            escribir_log("Confirmación realizada correctamente")

        finally:
            escribir_log("Fin del proceso de confirmación")

    def cancelar(self):

        try:
            self.estado = "cancelada"

            escribir_log(
                f"RESERVA CANCELADA | Cliente: {self.cliente.nombre} | Servicio: {self.servicio.nombre}"
            )

        except Exception as e:
            escribir_log(f"ERROR al cancelar reserva: {e}")

        finally:
            escribir_log("Fin del proceso de cancelación")

    def mostrar_info(self):

        print("Cliente:", self.cliente.nombre)
        print("Servicio:", self.servicio.nombre)
        print("Duración:", str(self.duracion) + " horas")
        print("Estado:", self.estado)
        print("Costo:", self.servicio.calcular_costo())
        