class Prestamo:
    def __init__(self, usuario, libro, fecha_prestamo, fecha_devolucion):
        self.usuario = usuario
        self.libro = libro
        self.fecha_prestamo = fecha_prestamo
        self.fecha_devolucion = fecha_devolucion

    def detalles_prestamo(self):
        return (f"Préstamo del libro '{self.libro.titulo}' a {self.usuario.nombre} "
                f"el {self.fecha_prestamo}, debe ser devuelto el {self.fecha_devolucion}.")