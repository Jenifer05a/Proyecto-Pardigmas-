from abc import ABC, abstractmethod
from datetime import datetime

class PeliculaNoDisponibleError(Exception):
    pass

class DatosIdentificacion:
    def __init__(self, nombre, apellido, correo, contrasena):
        self.nombre = nombre
        self.apellido = apellido
        self.correo = correo
        self.__contrasena = contrasena  # Atributo privado

    def verificar_contrasena(self, contrasena_ingresada):
        return self.__contrasena == contrasena_ingresada

class Usuario(DatosIdentificacion, ABC):
    def __init__(self, nombre, apellido, correo, contrasena):
        super().__init__(nombre, apellido, correo, contrasena)

    @abstractmethod
    def rentar_pelicula(self, pelicula):
        pass


class Cliente(Usuario):
    def __init__(self, nombre, apellido, correo, contrasena, id_cliente):
        super().__init__(nombre, apellido, correo, contrasena)
        self.id_cliente = id_cliente
        self.historial_rentas = []

    def rentar_pelicula(self, pelicula):
        try:
            pelicula.rentar()
            self.historial_rentas.append(pelicula)
            print(f"Cliente '{self.nombre}' ha rentado la película '{pelicula.nombre}'.")
        except PeliculaNoDisponibleError as e:
            print(f"[ERROR] {e}")

    def devolver_pelicula(self, pelicula):
        if pelicula in self.historial_rentas:
            pelicula.devolver()
            self.historial_rentas.remove(pelicula)
            print(f"Cliente '{self.nombre}' ha devuelto la película '{pelicula.nombre}'.")
        else:
            print(f"Cliente '{self.nombre}' no tiene esa película rentada.")


class Empleado(Usuario):
    def __init__(self, nombre, apellido, correo, contrasena, id_empleado):
        super().__init__(nombre, apellido, correo, contrasena)
        self.id_empleado = id_empleado

    def rentar_pelicula(self, pelicula):
        # Los empleados no rentan películas, solo pueden gestionar catálogo
        print(f"Empleado '{self.nombre}' está procesando la renta (no puede rentar películas).")

    def agregar_pelicula(self, catalogo, pelicula):
        catalogo.append(pelicula)
        print(f"Empleado '{self.nombre}' agregó la película '{pelicula.nombre}' al catálogo.")

    def eliminar_pelicula(self, catalogo, pelicula):
        if pelicula in catalogo:
            catalogo.remove(pelicula)
            print(f"Empleado '{self.nombre}' eliminó la película '{pelicula.nombre}' del catálogo.")
        else:
            print(f"La película '{pelicula.nombre}' no está en el catálogo.")

    def actualizar_pelicula(self, pelicula, nuevo_nombre):
        pelicula.nombre = nuevo_nombre
        print(f"Empleado '{self.nombre}' actualizó el nombre de la película a '{nuevo_nombre}'.")


class Pelicula:
    def __init__(self, nombre, genero, duracion, costo_renta, disponible=True):
        self.nombre = nombre
        self.genero = genero
        self.duracion = duracion
        self.costo_renta = costo_renta
        self.disponible = disponible

    def rentar(self):
        if not self.disponible:
            raise PeliculaNoDisponibleError(f"La película '{self.nombre}' no está disponible.")
        self.disponible = False
        print(f"Película '{self.nombre}' rentada correctamente.")

    def devolver(self):
        self.disponible = True
        print(f"Película '{self.nombre}' devuelta correctamente.")

    def __str__(self):
        estado = "Disponible" if self.disponible else "No disponible"
        return f"{self.nombre} ({self.genero}) - {estado}"

def procesar_renta(usuario, pelicula):
    usuario.rentar_pelicula(pelicula)

def main():
    # Crear catálogo
    catalogo = [
        Pelicula("Matrix", "Sci-Fi", 2.5, 30),
        Pelicula("Titanic", "Drama", 3.0, 25),
        Pelicula("Inception", "Thriller", 2.8, 28)
    ]

    # Crear cliente y empleado
    cliente1 = Cliente("Ana", "Gómez", "ana@example.com", "1234", id_cliente=1)
    empleado1 = Empleado("Luis", "Torres", "luis@example.com", "admin123", id_empleado=101)

    # Mostrar catálogo
    print("\n--- Catálogo inicial ---")
    for peli in catalogo:
        print(peli)

    # Cliente renta Matrix
    print("\n--- Cliente renta Matrix ---")
    procesar_renta(cliente1, catalogo[0])  # Matrix

    # Cliente intenta rentar Matrix otra vez (no disponible)
    print("\n--- Cliente intenta rentar Matrix de nuevo ---")
    procesar_renta(cliente1, catalogo[0])

    # Cliente devuelve Matrix
    print("\n--- Cliente devuelve Matrix ---")
    cliente1.devolver_pelicula(catalogo[0])

    # Empleado agrega una nueva película
    print("\n--- Empleado agrega nueva película ---")
    nueva_pelicula = Pelicula("Interstellar", "Sci-Fi", 3.0, 35)
    empleado1.agregar_pelicula(catalogo, nueva_pelicula)

    # Mostrar catálogo actualizado
    print("\n--- Catálogo actualizado ---")
    for peli in catalogo:
        print(peli)

    # Empleado actualiza nombre de Titanic
    print("\n--- Empleado actualiza nombre de Titanic ---")
    empleado1.actualizar_pelicula(catalogo[1], "Titanic Remasterizado")

    # Empleado elimina Inception
    print("\n--- Empleado elimina Inception ---")
    empleado1.eliminar_pelicula(catalogo, catalogo[2])

    # Mostrar catálogo final
    print("\n--- Catálogo final ---")
    for peli in catalogo:
        print(peli)
if __name__ == "__main__":
    main()