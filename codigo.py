# Definición de la función 'datos'
def datos(a, b):
    """
    Verifica si a es menor que b y ambos son mayores que 0.
    Retorna True si las condiciones se cumplen, de lo contrario, False.
    """
    return a < b and a > 0 and b > 0

# Definición de la función 'multiplo'
def multiplo(a, b):
    """
    Imprime los múltiplos de 3 entre a y b si cumplen los requisitos.
    """
    if datos(a, b):  # Verifica si los números cumplen los requisitos llamando a la función 'datos'
        for i in range(a, b + 1):  # Recorre los números de a hasta b (inclusive)
            if i % 3 == 0:  # Verifica si el número es múltiplo de 3
                print(i)  # Imprime el múltiplo de 3
    else:
        print("Los números no cumplen los requisitos.")  # Mensaje de error si no se cumplen los requisitos

# Solicitar los números a y b al usuario
a = int(input("Ingrese el número a: "))
b = int(input("Ingrese el número b: "))

# Llamar a la función 'multiplo' con los valores ingresados por el usuario
multiplo(a, b)
