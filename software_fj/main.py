from cliente import Cliente
from reserva import Reserva
from reserva_sala import ReservaSala
from alquiler_equipo import AlquilerEquipo
from asesoria import Asesoria

print("=== INICIO DEL SISTEMA ===")

# =========================
# OPERACIONES VÁLIDAS
# =========================

cliente1 = Cliente("didier", "didier@gmail.com", "312456789")

# SERVICIOS
sala = ReservaSala("Sala Premium", 4)

equipo = AlquilerEquipo("Computadores", 1, 2)

asesoria = Asesoria("Python", 3, "basico")

# RESERVAS
r1 = Reserva(cliente1, sala, 4)
r2 = Reserva(cliente1, equipo, 1)
r3 = Reserva(cliente1, asesoria, 3)

# MOSTRAR Y CONFIRMAR
r1.mostrar_info()
r1.confirmar()
print("Estado:", r1.estado)

r1.cancelar()
print("Estado cancelado:", r1.estado)

print("----")

r2.mostrar_info()
r2.confirmar()
print("Estado:", r2.estado)

print("----")

r3.mostrar_info()
r3.confirmar()
print("Estado:", r3.estado)

print("\n=== OPERACIONES CON ERROR ===")

# =========================
# OPERACIONES INVÁLIDAS
# =========================

# Cliente inválido
try:
    Cliente("", "malcorreo", "abc")

except Exception as e:
    print("Error cliente:", e)

# Reserva sin servicio
try:
    Reserva(cliente1, None, 2)

except Exception as e:
    print("Error reserva:", e)

# Reserva inválida total
try:
    Reserva(None, None, 0)

except Exception as e:
    print("Error general:", e)

# Servicio inválido
try:
    Reserva(cliente1, "", 2)

except Exception as e:
    print("Error servicio:", e)

# Error de acceso
try:
    print(cliente1.telefono[100])

except Exception as e:
    print("Error acceso:", e)

print("=== FIN DEL SISTEMA ===")

