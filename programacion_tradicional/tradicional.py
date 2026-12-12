# Programa de gestion de mascotas usando programacion tradicional (funciones y variables)


def registrar_mascota():
    # Solicita los datos basicos de la mascota por teclado
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie de la mascota (perro, gato, ave, etc.): ")
    edad = input("Ingrese la edad de la mascota: ")
    return nombre, especie, edad


def mostrar_mascota(nombre, especie, edad):
    # Muestra la informacion registrada de forma organizada
    print("\n--- Informacion de la Mascota (Programacion Tradicional) ---")
    print("Nombre:", nombre)
    print("Especie:", especie)
    print("Edad:", edad)


def main():
    # Funcion principal que coordina el registro y la visualizacion
    nombre, especie, edad = registrar_mascota()
    mostrar_mascota(nombre, especie, edad)


# Ejecuta el programa principal
if __name__ == "__main__":
    main()
