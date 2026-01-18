class Usuario:
    def __init__(self, nombre, correo):
        self.nombre = nombre
        self.correo = correo

    def informacion(self):
        return f"Usuario: {self.nombre}, Correo: {self.correo}"