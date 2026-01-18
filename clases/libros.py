class Libros:
    def __init__(self, titulo, autor, anio_publicacion):
        self.titulo = titulo
        self.autor = autor
        self.anio_publicacion = anio_publicacion

    def descripcion(self):
        return f"'{self.titulo}' por {self.autor}, publicado en {self.anio_publicacion}."  
    
    