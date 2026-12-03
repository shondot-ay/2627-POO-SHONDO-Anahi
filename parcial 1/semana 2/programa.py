class Libro:
    """Representa un libro del mundo real."""

    def __init__(self, titulo, autor, precio, paginas):
        self.titulo = titulo
        self.autor = autor
        self.precio = precio
        self.paginas = paginas

    def mostrar_informacion(self):
        return (
            f'Título: {self.titulo}\n'
            f'Autor: {self.autor}\n'
            f'Precio: ${self.precio:.2f}\n'
            f'Páginas: {self.paginas}'
        )

    def aplicar_descuento(self, porcentaje):
        if 0 <= porcentaje <= 100:
            descuento = self.precio * porcentaje / 100
            self.precio -= descuento
            return f'Nuevo precio: ${self.precio:.2f}'
        return 'El porcentaje debe estar entre 0 y 100.'

    def es_libro_extenso(self):
        if self.paginas >= 300:
            return f'{self.titulo} es un libro extenso.'
        return f'{self.titulo} no es un libro extenso.'


libro_uno = Libro('Cien años de soledad', 'Gabriel García Márquez', 25.50, 471)
libro_dos = Libro('El principito', 'Antoine de Saint-Exupéry', 12.75, 96)

print('LIBRO 1')
print(libro_uno.mostrar_informacion())
print(libro_uno.es_libro_extenso())
print(libro_uno.aplicar_descuento(10))

print('\nLIBRO 2')
print(libro_dos.mostrar_informacion())
print(libro_dos.es_libro_extenso())
