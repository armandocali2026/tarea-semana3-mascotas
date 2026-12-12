# Programa principal que utiliza la clase Mascota desde mascota.py

from mascota import Mascota


def main():
    # Solicita los datos para crear un objeto Mascota
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie de la mascota (perro, gato, ave, etc.): ")
    edad = int(input("Ingrese la edad de la mascota (en anos): "))

    # Instancia (crea) el objeto Mascota a partir de la clase
    mi_mascota = Mascota(nombre, especie, edad)

    # Llama a los metodos del objeto
    mi_mascota.mostrar_informacion()
    mi_mascota.cumplir_anos()
    mi_mascota.mostrar_informacion()


if __name__ == "__main__":
    main()
