from clases.libros import Libros
from clases.usuarios import Usuario
from clases.prestamos import Prestamo

def main ():
    # Crear instancias de Usuario y Libros
    input_nombre = input("Ingrese el nombre del usuario: ")
    input_correo = input("Ingrese el correo del usuario: ")
    usuario1 = Usuario(input_nombre, input_correo)

    input_titulo = input("Ingrese el título del libro: ")
    input_autor = input("Ingrese el autor del libro: ") 
    input_anio = input("Ingrese el año de publicación del libro: ")
    libro1 = Libros(input_titulo, input_autor, input_anio)

    # Crear una instancia de Prestamo
    input_fecha_prestamo = input("Ingrese la fecha de préstamo (YYYY-MM-DD): ")
    input_fecha_devolucion = input("Ingrese la fecha de devolución (YYYY-MM-DD): ")

    prestamo1 = Prestamo(usuario1, libro1, input_fecha_prestamo, input_fecha_devolucion)

    # Mostrar información
    print(usuario1.informacion())
    print(libro1.descripcion())
    print(prestamo1.detalles_prestamo())
    

if __name__ == "__main__":
    main()

