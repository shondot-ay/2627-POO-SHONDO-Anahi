# Gestión de mascotas en Python

Este proyecto resuelve el registro y la presentación de los datos básicos de
una mascota —nombre, especie y edad— con dos enfoques de programación.

## Estructura

```text
programacion_tradicional/
└── tradicional.py
programacion_poo/
├── main.py
└── mascota.py
```

## Programación tradicional

El programa usa funciones y variables, sin definir clases ni crear instancias.
Solicita por teclado los datos de una mascota y muestra la información
organizada.

```bash
python programacion_tradicional/tradicional.py
```

## Programación orientada a objetos

`mascota.py` define la clase `Mascota`, con los atributos `nombre`, `especie`
y `edad`, además de los métodos `mostrar_informacion()` y `hacer_sonido()`.
La clase abstrae los datos y comportamientos de una mascota. `main.py` solicita
los datos de dos mascotas, crea sus objetos y ejecuta ambos métodos.

```bash
python programacion_poo/main.py
```

Se requiere Python 3. La especie `perro` produce «¡Guau!» y `gato` produce
«¡Miau!»; para otras especies se muestra un sonido genérico.