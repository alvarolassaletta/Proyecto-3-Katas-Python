#Concatena una lista de palabras. Usa la función reduce().

from functools import reduce

def concatenate_strings(list_of_strings):
    """
        Toma una lista de palabras y  devuelve una cadena concatenada.
        
        Args:
        list_of_strings (list): Una lista de palabras.

        Returns:
        str: la cadena concatenada
    """
    return reduce(lambda word1,word2: word1+" "+word2,list_of_strings)
    #si se quiere que no  haya espacios en la cadena se puede eliminar el " " de la concatenación                                        

some_string = 'Recuerda que para usar  el método reduce hay que importarlo de functools'
print(concatenate_strings(some_string.split()))
#Recuerda que para usar el meteodo reduce hay que importarlo de functools


# con reduce  pero sin lambda 

def aplicar_a_reduce(word1,word2):
    return word1+" "+word2

def concatenate_strings_no_lambda(list_of_strings):
     return reduce(aplicar_a_reduce,list_of_strings)

print(concatenate_strings_no_lambda(some_string.split()))
