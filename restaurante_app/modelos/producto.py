# Esta clase representa un plato del menú del restaurante.
class Producto:
    """Representa un plato disponible en el restaurante."""

    # El constructor recibe los datos que identifican al producto.
    def __init__(self, nombre, region, precio, disponible=True):
        # Los atributos almacenan nombre, región, precio y disponibilidad.
        self.nombre = nombre
        self.region = region
        self.precio = precio
        self.disponible = disponible

    # Este método permite comprobar si el producto está disponible.
    def esta_disponible(self):
        """Indica si el producto puede agregarse a un pedido."""
        return self.disponible

    # __str__ define el texto mostrado al imprimir el producto.
    def __str__(self):
        estado = "Disponible" if self.disponible else "No disponible"
        return f"{self.nombre} ({self.region}) - ${self.precio:.2f} - {estado}"
