# Numpy [Python]
# Ejercicios de práctica

# Autor: Alumno. Mauro Gabriel Gonza Roda
# Version: 1.0

# IMPORTANTE: NO borrar los comentarios
# que aparecen en verde con el hashtag "#"

# Ejercicios con lambda


if __name__ == '__main__':
    print("Bienvenidos a otra clase de Python")
    
    # Lambda expression
    # 1)
    # Realizar una funcion lambda que retorne el tamaño
    # (len) de un string pasado como parámetro

    # len_string = lambda......

    # Lista de string
    palabras = ['love', 'casa', 'programacion']

    # 1) Realizar una funcion lambda que retorne el tamaño
    # (len) de un string pasado como parámetro
    len_string = lambda x: len(x)

    print(len_string('mauro roda'))

    # 2) Utilice la función map para mapear una lambda expression
    # que retorne el tamaño (len) de cada texto
    palabras_len = list(map(lambda x: len(x), palabras))

    print(palabras_len)

    print(palabras_len)
    
    palabras_len = list(map(lambda x: len(x), palabras))

    print(palabras_len)

    print("terminamos")