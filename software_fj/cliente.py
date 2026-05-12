class Cliente:

    def __init__(self, nombre, correo, telefono):

        if nombre == "":
            raise ValueError("El nombre no puede estar vacio")

        if "@" not in correo or "." not in correo:
            raise ValueError("correo invalido")

        if not telefono.isdigit():
            raise ValueError("el telefono solo debe contener numeros")

        self.nombre = nombre
        self.correo = correo
        self.telefono = telefono
        