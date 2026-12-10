class Mascota:
    """Representa una mascota y reúne sus datos y comportamientos."""

    def __init__(self, nombre, especie, edad):
        # Los atributos describen el estado de cada objeto mascota.
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        """Presenta los datos de la mascota sin exponer su implementación."""
        edad_texto = "año" if self.edad == 1 else "años"
        print(f"Nombre:  {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad:    {self.edad} {edad_texto}")

    def hacer_sonido(self):
        """Muestra un sonido de acuerdo con la especie."""
        sonidos = {"perro": "¡Guau!", "gato": "¡Miau!"}
        sonido = sonidos.get(self.especie.casefold(), "¡Hola!")
        print(f"{self.nombre} hace: {sonido}")
