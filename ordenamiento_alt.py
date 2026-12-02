def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        hubo_cambio = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                hubo_cambio = True
        if not hubo_cambio:
            break
    return arr


def shell_sort(arr):
    n = len(arr)
    gap = n // 2
    while gap > 0:
        for i in range(gap, n):
            actual = arr[i]
            j = i
            while j >= gap and arr[j - gap] > actual:
                arr[j] = arr[j - gap]
                j -= gap
            arr[j] = actual
        gap //= 2
    return arr


def quicksort(arr):
    if len(arr) <= 1:
        return arr
    pivote = arr[len(arr) // 2]
    menores = [x for x in arr if x < pivote]
    iguales = [x for x in arr if x == pivote]
    mayores = [x for x in arr if x > pivote]
    return quicksort(menores) + iguales + quicksort(mayores)