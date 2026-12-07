"""Operaciones de la calculadora científica."""


def suma(a, b):
    return a + b


def resta(a, b):
    return a - b


def multiplicacion(a, b):
    return a * b


def division(a, b):
    return a / b


def raiz(x):
    # Newton-Raphson: promedio de y y x/y.
    if x < 0:
        raise ValueError("Raíz fuera de los reales")
    if x == 0:
        return 0.0
    y = x if x >= 1 else 1.0
    for _ in range(1100):
        nuevo = division(suma(y, division(x, y)), 2)
        if nuevo == y:
            return nuevo
        if abs(resta(nuevo, y)) <= multiplicacion(1e-14, nuevo):
            return nuevo
        y = nuevo
    raise ArithmeticError("Sin convergencia")


def exponencial(x):
    # Taylor con reducción de argumento y cuadrados sucesivos.
    if not -20 <= x <= 20:
        raise ValueError("Intervalo admitido: [-20, 20]")
    k = 0
    while abs(x) > 0.5:
        x = division(x, 2)
        k = suma(k, 1)
    total = termino = 1.0
    for n in range(1, 21):
        termino = division(multiplicacion(termino, x), n)
        total = suma(total, termino)
    for _ in range(k):
        total = multiplicacion(total, total)
    return total
