def calcular_promedio(numeros):
    """
    Calcula el promedio de una lista de números.

    Args:
        numeros (list): Lista de valores numéricos.

    Returns:
        float: Promedio de los números.
    """
    if len(numeros) == 0:
        return 0

    promedio = sum(numeros) / len(numeros)
    return promedio


datos = [8, 9, 10, 7, 6]

resultado = calcular_promedio(datos)

print("El promedio es:", resultado)
