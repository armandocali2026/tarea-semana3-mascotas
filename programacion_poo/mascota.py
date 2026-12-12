# Clase Mascota para el enfoque de Programacion Orientada a Objetos (POO)


class Mascota:
    def __init__(self, nombre, especie, edad):
        # Atributos encapsulados dentro de cada objeto Mascota
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        # Metodo propio del objeto para mostrar sus datos
        print("\n--- Informacion de la Mascota (POO) ---")
        print("Nombre:", self.nombre)
        print("Especie:", self.especie)
        print("Edad:", self.edad)

    def cumplir_anos(self):
        # Metodo que modifica el estado interno (edad) de la mascota
        self.edad += 1
        print(f"{self.nombre} ha cumplido anos. Nueva edad: {self.edad}")
