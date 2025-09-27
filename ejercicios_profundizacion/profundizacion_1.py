# Numpy [Python]
# Ejercicios de profundización (Versión Modificada)

# Autor: Alumno. Mauro Gabriel Gonza Roda
# Version: 1.0

# NOTA: 
# Estos ejercicios son de mayor dificultad que los de clase y práctica.
# Están pensados para aquellos con conocimientos previo o que dispongan
# de mucho más tiempo para abordar estos temas por su cuenta.
# Requiere mayor tiempo de dedicación e investigación autodidacta.

# IMPORTANTE: NO borrar los comentarios en VERDE o NARANJA

'''
Enunciado Modificado:
El objetivo es simular un juego de dados.

1) Generar una lista de 5 números aleatorios, simulando 5 dados.
   Estos 5 números deben estar comprendidos entre 1 y 6 inclusive.
2) Luego de generar la lista, sumar los números y ver si el resultado
   de la suma es menor o igual a 20.
   a) Si el número es menor o igual a 20, se imprime en pantalla
      la suma y los números obtenidos.
   b) Si el número es mayor a 20, se debe informar al usuario que perdió.
'''

import random

if __name__ == '__main__':
    print('Comenzamos a divertirnos con los dados!')
    
    # 1. Generar la lista de 5 lanzamientos de dados
    lanzamientos = [random.randint(1, 6) for _ in range(5)]

    # 2. Sumar los elementos de la lista
    suma_total = sum(lanzamientos)

    # 3. Comprobar la condición y mostrar el resultado
    objetivo = 20
    if suma_total <= objetivo:
        print('¡Buen lanzamiento!')
        print('Resultados de los dados:', lanzamientos)
        print(f'La suma total es: {suma_total} (Menor o igual a {objetivo})')
    else:
        print(f'¡Mala suerte! La suma fue {suma_total}, que es mayor a {objetivo}.')
        print('Resultados de los dados:', lanzamientos)

    print("terminamos")