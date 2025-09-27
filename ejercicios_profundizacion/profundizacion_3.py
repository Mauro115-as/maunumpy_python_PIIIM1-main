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
Se dispone del diccionario "producto" que se utiliza para
traducir el número ID de un producto en su nombre.

Por otro lado se dispone de la lista de productos comprados "lista_compra_id"
por un cliente con sus códigos de productos.

El objetivo es crear una nueva lista "lista_compra_productos" que sea la
transformación de la lista "lista_compra_id", reemplazando cada ID
por el nombre del producto correspondiente. Si un ID no se encuentra en el
diccionario, se debe almacenar 'Producto Desconocido'.
'''

if __name__ == '__main__':
    print("Acercamiento al uso de datos relacionales")

    # Diccionario de productos modificado (Material de oficina)
    producto = {
                101: 'Lápiz',
                205: 'Cuaderno',
                330: 'Goma de borrar',
                415: 'Regla',
                520: 'Sacapuntas',
                }
    
    # Lista de IDs de compra modificada, incluyendo IDs que no existen
    lista_compra_id = [101, 415, 999, 205, 330, 101, 800]

    # La lógica se mantiene: se usa comprensión de listas y el método .get()
    # para traducir los IDs. Si el ID no se encuentra, .get() devuelve
    # el valor por defecto 'Producto Desconocido'.
    
    # La función lambda fue renombrada para mayor claridad
    obtener_nombre_producto = lambda id_prod: producto.get(id_prod, 'Producto Desconocido')
    
    lista_compra_productos = [obtener_nombre_producto(id) for id in lista_compra_id]
        
    print("Lista de IDs comprados:", lista_compra_id)
    print("Lista de productos traducida:", lista_compra_productos)
    
    print("terminamos")