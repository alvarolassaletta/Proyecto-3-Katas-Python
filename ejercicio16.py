#Escribe una función que tome una cadena de texto y un número entero n como parámetros y devuelva una lista de todas las palabras que sean más largas que n. Usa la función filter().

def word_length_greater_than(long_string, threshold):
    """
        Funcion que toma una cadena y un numero entero y devuelve uan lista con todas las palabras de la cadena 
        cuya longitud es mayor que el numero entero

        Args:
        long_string (str): La cadena de texto a procesar
        threshold (int): El numero entero que se comparara con la longitud de las palabras

        Returns:
        list: Una lista con todas las palabras de la cadena cuya longitud es mayor que el numero
    """
    if not isinstance(long_string,str):
        raise TypeError('La entrada debe ser una cadena de texto')
    if not isinstance(threshold,int):
        raise TypeError('El limite debe ser un numero entero')

    resultado_filtered= filter( lambda word:len(word)>threshold,long_string.split())
    return list(resultado_filtered)


try:
    long_string = 'So this is how liberty dies. With cheering, and applause'
    print(word_length_greater_than(long_string,5))

except TypeError as e:
    print(f'Error: {e}')
except Exception as e:
    print(f'Error: {e}')
