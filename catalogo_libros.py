class Libro:
    def __init__(self, id_libro, titulo, autor):
        self.id_libro = id_libro
        self.titulo = titulo
        self.autor = autor

    def __repr__(self):
        return f"[{self.id_libro}] {self.titulo} - {self.autor}"


def quicksort_libros(libros):
    if len(libros) <= 1:
        return libros
    pivote = libros[len(libros) // 2]
    menores = [lib for lib in libros if lib.id_libro < pivote.id_libro]
    iguales = [lib for lib in libros if lib.id_libro == pivote.id_libro]
    mayores = [lib for lib in libros if lib.id_libro > pivote.id_libro]
    return quicksort_libros(menores) + iguales + quicksort_libros(mayores)


def buscar_por_codigo_binaria(libros_ordenados, id_buscado):
    izquierda = 0
    derecha = len(libros_ordenados) - 1

    while izquierda <= derecha:
        medio = (izquierda + derecha) // 2
        actual_id = libros_ordenados[medio].id_libro
        if actual_id == id_buscado:
            return libros_ordenados[medio]
        elif actual_id < id_buscado:
            izquierda = medio + 1
        else:
            derecha = medio - 1
    return None


def buscar_por_titulo_secuencial(libros, fragmento_titulo):
    termino = fragmento_titulo.lower()
    return [lib for lib in libros if termino in lib.titulo.lower()]


if __name__ == "__main__":
    catalogo = [
        Libro(305, "Estructuras de Datos en Python", "Ana Torres"),
        Libro(102, "Fundamentos de Algoritmos", "Carlos Méndez"),
        Libro(410, "Diseño de Bases de Datos", "Lucía Herrera"),
        Libro(215, "Introducción a la Programación", "Diego Castro"),
    ]

    catalogo_ordenado = quicksort_libros(catalogo)
    print("Catálogo ordenado por código:")
    for libro in catalogo_ordenado:
        print(" ", libro)

    encontrado = buscar_por_codigo_binaria(catalogo_ordenado, 215)
    print("\nBúsqueda binaria por código 215:", encontrado)

    coincidencias = buscar_por_titulo_secuencial(catalogo_ordenado, "datos")
    print("Búsqueda secuencial por título ('datos'):", coincidencias)