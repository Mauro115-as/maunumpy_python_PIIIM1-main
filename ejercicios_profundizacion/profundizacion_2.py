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
Enunciado:
Dado una lista de nombres de personas "nombres" se desea
obtener una nueva lista filtrada que llamaremos "nombres_filtrados"
La lista se debe filtrar por comprensión de listas utilizando la
lista "padron" como parámetro.
La lista filtrada solo deberá tener aquellos nombres que empiecen
con alguna de las letras aceptadas en el "padron".
'''

if __name__ == '__main__':
    print('Comenzamos a ponernos serios!')

    # Nuevos datos para el padrón y los nombres
    padron = ['P', 'S', 'M', 'L']

    nombres = ['Pedro', 'Ana', 'Sofia', 'Luis', 'Marta', 'Carlos', 'Lucia', 'Miguel']

    # La lógica para resolver el problema sigue siendo la misma.
    # Se filtra la lista "nombres" si la primera letra de cada nombre
    # se encuentra en la lista "padron".
    
    nombres_filtrados = [x for x in nombres if x[0] in padron]

    print('Padrón de letras permitidas:', padron)
    print('Lista original de nombres:', nombres)
    print('Nombres Filtrados:', nombres_filtrados)

    print("terminamos")