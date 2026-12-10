def registrar_mascota():
    """Solicita los datos de una mascota y los envía para mostrarlos."""
    # Se capturan los tres datos desde el teclado y se guardan en variables.
    print("REGISTRO DE MASCOTA")
    nombre = input("Nombre: ").strip()
    especie = input("Especie: ").strip()
    edad = int(input("Edad en años: "))

    # La función de presentación recibe los datos como argumentos.
    mostrar_informacion(nombre, especie, edad)


def mostrar_informacion(nombre, especie, edad):
    """Muestra ordenadamente los datos recibidos."""
    edad_texto = "año" if edad == 1 else "años"
    print("\nINFORMACIÓN DE LA MASCOTA")
    print(f"Nombre:  {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad:    {edad} {edad_texto}")


if __name__ == "__main__":
    registrar_mascota()
