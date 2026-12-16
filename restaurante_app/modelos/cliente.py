# Esta clase representa a un cliente y conserva su pedido.
class Cliente:
    """Representa a un cliente y conserva los productos de su pedido."""

    # El constructor recibe el nombre del cliente y su número de mesa.
    def __init__(self, nombre, mesa):
        # Los atributos guardan los datos del cliente y una lista de pedidos.
        self.nombre = nombre
        self.mesa = mesa
        self.pedidos = []

    # Agrega un producto seleccionado a la lista del cliente.
    def agregar_producto(self, producto):
        """Agrega un producto a la lista de pedidos del cliente."""
        self.pedidos.append(producto)

    # Recorre los productos pedidos y calcula la suma de sus precios.
    def calcular_total(self):
        """Suma los precios de todos los productos pedidos."""
        total = 0
        for producto in self.pedidos:
            total += producto.precio
        return total

    # __str__ define la presentación de los datos del cliente.
    def __str__(self):
        return f"Cliente: {self.nombre} - Mesa: {self.mesa}"
