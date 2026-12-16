# Sistema de Gestión de Restaurante Ecuatoriano

**Nombre completo del estudiante: [Anahi Shondo]**

## Descripción

Este proyecto es una aplicación básica en Python para registrar y mostrar pedidos de un restaurante de comida ecuatoriana. Permite administrar productos del menú, clientes por mesa y los pedidos asociados a cada cliente.

## Estructura modular

```text
restaurante_app/
├── modelos/
│   ├── producto.py
│   └── cliente.py
├── servicios/
│   └── restaurante.py
├── main.py
└── README.md
```

- `modelos/producto.py`: contiene la clase `Producto`, que representa los platos con su nombre, región, precio y disponibilidad.
- `modelos/cliente.py`: contiene la clase `Cliente`, que representa al cliente, su mesa y la lista de productos pedidos.
- `servicios/restaurante.py`: contiene la clase `Restaurante`, que administra el menú, los clientes y la asignación de pedidos.
- `main.py`: crea ejemplos de productos y clientes, registra los pedidos y muestra los resultados en consola.
- `README.md`: documenta el propósito del sistema y la organización del proyecto.

## Ejecución

Desde la carpeta que contiene `restaurante_app`, ejecutar como módulo:

```bash
python -m restaurante_app.main
```

También puede ejecutarse directamente desde la carpeta `restaurante_app`:

```bash
python main.py
```

## Reflexión sobre modularización

La modularización permite dividir el programa en partes pequeñas con responsabilidades claras. Los modelos representan los datos principales, el servicio coordina las operaciones y `main.py` organiza la ejecución del ejemplo. Esta separación facilita comprender el código, corregir errores y reutilizar las clases sin mezclar toda la lógica en un solo archivo.
