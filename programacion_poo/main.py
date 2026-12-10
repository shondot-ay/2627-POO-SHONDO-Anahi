from mascota import Mascota


def crear_mascota(numero):
    """Solicita los datos y crea una mascota."""
    print(f"\nREGISTRO DE LA MASCOTA {numero}")
    nombre = input("Nombre: ").strip()
    especie = input("Especie: ").strip()
    edad = int(input("Edad en años: "))
    return Mascota(nombre, especie, edad)


if __name__ == "__main__":
    # Cada variable contiene un objeto independiente de la clase Mascota.
    mascotas = [crear_mascota(1), crear_mascota(2)]

    # Se ejecutan los métodos de cada objeto para presentar sus datos y sonido.
    for numero, mascota in enumerate(mascotas, start=1):
        print(f"\nMASCOTA {numero}")
        mascota.mostrar_informacion()
        mascota.hacer_sonido()
