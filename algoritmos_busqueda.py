def busqueda_secuencial(arr, objetivo):
    for indice, elemento in enumerate(arr):
        if elemento == objetivo:
            return indice
    return -1


def busqueda_binaria(arr, objetivo):
    izquierda = 0
    derecha = len(arr) - 1

    while izquierda <= derecha:
        medio = (izquierda + derecha) // 2
        if arr[medio] == objetivo:
            return medio
        elif arr[medio] < objetivo:
            izquierda = medio + 1
        else:
            derecha = medio - 1

    return -1