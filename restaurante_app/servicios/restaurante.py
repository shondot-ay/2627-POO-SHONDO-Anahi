# Las importaciones permiten usar las clases de los modelos.
try:
    from ..modelos.producto import Producto
    from ..modelos.cliente import Cliente
except ImportError:
    from modelos.producto import Producto
    from modelos.cliente import Cliente


# Esta clase coordina el menú, los clientes y los pedidos.
class Restaurante:
    """Administra el menú, los clientes y los pedidos."""

    # El constructor recibe el nombre y crea las listas principales.
    def __init__(self, nombre):
        self.nombre = nombre
        self.lista_productos = []
        self.lista_clientes = []

    # Registra un objeto Producto en el menú del restaurante.
    def registrar_producto(self, producto):
        """Añade un producto al menú del restaurante."""
        self.lista_productos.append(producto)

    # Registra un objeto Cliente en la lista de clientes.
    def registrar_cliente(self, cliente):
        """Añade un cliente a la lista del restaurante."""
        self.lista_clientes.append(cliente)

    # Muestra cada producto disponible en el menú.
    def mostrar_menu(self):
        """Muestra todos los productos registrados."""
        print(f"\nMenú de {self.nombre}")
        for producto in self.lista_productos:
            print(f"- {producto}")

    # Asigna un producto a un cliente si el producto está disponible.
    def registrar_producto_a_cliente(self, cliente, producto):
        """Asigna un producto disponible al pedido de un cliente."""
        if not producto.esta_disponible():
            print(f"No se pudo agregar {producto.nombre}: no está disponible.")
            return False

        cliente.agregar_producto(producto)
        print(f"{producto.nombre} agregado al pedido de {cliente.nombre}.")
        return True

    # Busca un cliente por su nombre dentro de la lista registrada.
    def buscar_cliente(self, nombre):
        """Busca un cliente por nombre."""
        for cliente in self.lista_clientes:
            if cliente.nombre.lower() == nombre.lower():
                return cliente
        return None

    # Presenta los productos pedidos y el total calculado del cliente.
    def mostrar_pedido_cliente(self, cliente):
        """Muestra el detalle y el total del pedido."""
        print(f"\nPedido de {cliente.nombre} - Mesa {cliente.mesa}")
        if len(cliente.pedidos) == 0:
            print("No hay productos registrados.")
        else:
            for producto in cliente.pedidos:
                print(f"- {producto.nombre}: ${producto.precio:.2f}")
        print(f"Total: ${cliente.calcular_total():.2f}")
