# Las importaciones cargan las clases desde sus módulos correspondientes.
try:
    from .modelos.producto import Producto
    from .modelos.cliente import Cliente
    from .servicios.restaurante import Restaurante
except ImportError:
    from modelos.producto import Producto
    from modelos.cliente import Cliente
    from servicios.restaurante import Restaurante


# Esta línea crea el restaurante que administrará el menú y los pedidos.
restaurante = Restaurante("Sabores del Ecuador")

# Cada objeto representa un plato ecuatoriano con su región y precio.
encebollado = Producto("Encebollado", "Costa", 3.50)
hornado = Producto("Hornado", "Sierra", 5.25)
cevichocho = Producto("Cevichocho", "Sierra", 2.75)
bolon = Producto("Bolón de verde", "Costa", 2.50)
guatita = Producto("Guatita", "Costa", 4.00)

# Estas líneas agregan los productos al menú del restaurante.
restaurante.registrar_producto(encebollado)
restaurante.registrar_producto(hornado)
restaurante.registrar_producto(cevichocho)
restaurante.registrar_producto(bolon)
restaurante.registrar_producto(guatita)

# Cada objeto representa a un cliente ubicado en una mesa.
ana = Cliente("Ana Torres", 3)
luis = Cliente("Luis Pérez", 5)
sofia = Cliente("Sofía Andrade", 8)

# Las siguientes líneas registran los clientes en el restaurante.
restaurante.registrar_cliente(ana)
restaurante.registrar_cliente(luis)
restaurante.registrar_cliente(sofia)

# Cada pedido se asigna a un cliente específico.
restaurante.registrar_producto_a_cliente(ana, encebollado)
restaurante.registrar_producto_a_cliente(ana, bolon)
restaurante.registrar_producto_a_cliente(luis, hornado)
restaurante.registrar_producto_a_cliente(luis, guatita)
restaurante.registrar_producto_a_cliente(sofia, cevichocho)

# Finalmente se muestra el menú y el resumen de todos los pedidos.
restaurante.mostrar_menu()
for cliente in restaurante.lista_clientes:
    restaurante.mostrar_pedido_cliente(cliente)
