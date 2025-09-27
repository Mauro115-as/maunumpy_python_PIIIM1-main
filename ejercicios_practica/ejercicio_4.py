# Numpy [Python]
# Ejercicios de práctica

# Autor: Alumno. Mauro Gabriel Gonza Roda
# Version: 1.0

# IMPORTANTE: NO borrar los comentarios
# que aparecen en verde con el hashtag "#"

# Ejercicios con comprensión de listas


if __name__ == '__main__':
    print("Bienvenidos a otra clase de Python")
    
    # Utilizar comprensión de listas con condicionales

    # 1)
    # Utilizar comprensión de listas para convertir
    # una lista de números como str en números tipo int
    # sería un conversor string --> int
    # Ojo! Tener cuidado con lo string/caracteres
    # que no son números, utilizar condicionales para detectarlos
    # reemplazar dicho str "no numérico" por 0
    # TIP: Recomendamos ver el método "isdigit" de strings
    # para aplicar en este caso.

    list_numeros_str = ['5', '2', '3', '', '7', 'NaN']
    
    # Solución:
    # Se usa isdigit() para verificar si el string es un número.
    # Si lo es, se convierte a entero con int(), sino se reemplaza por 0.
    lista_numeros = [int(x) if x.isdigit() else 0 for x in list_numeros_str]

    print(lista_numeros)

    # ¿Ya terminaron el ejercicio? ¿Por qué no prueban
    # hacer negativo alguno de los números de la lista?
    # ¿Qué sucede con isdigit? Sorprendente no?

    list_numeros_str_neg = ['-5', '-2', '3', '', '7', 'NaN']

    # Solución para el desafío:
    # isdigit() no funciona con el signo '-', por lo que '-5' no es reconocido.
    # Una solución más robusta sería intentar la conversión y capturar el error.
    # Pero para mantenerlo simple con isdigit, el resultado es el siguiente:
    lista_numeros_neg = [int(x) if x.isdigit() else 0 for x in list_numeros_str_neg]

    print(lista_numeros_neg)
    
    print('isdigit() no considera el signo "-" como un dígito, por eso los negativos se convierten en 0.')

    print("terminamos")