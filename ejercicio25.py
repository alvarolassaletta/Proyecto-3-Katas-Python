#Crea una función que cuente el número de caracteres en una cadena de texto dada.

from functools import reduce

## con reduce 
def count_characters(some_string):
    """
        Cuenta los caracteres de una cadena de texto dada.
        Recibe la cadena y elimina los espacios en blanco para que no se cuenten como un caracter 

        Args:
            some_string(str): string cuyos caracteres se cuentan 

        Returns:
        int: numero de caracteres de la cadena 

    """
    formatted_string =some_string.strip().replace(" ","")
    return  reduce(lambda accumulator,character :accumulator +1,formatted_string,0)
    ##a reduce  cuando 

print(count_characters('Haciendo los ejercicios de Python'))
#29


##con reduce pero sin lambda 
def aplicar_a_reduce(accumulator,character):
    accumulator+=1
    return accumulator

def count_characters_no_lambda(some_string):
    formatted_string =some_string.strip().replace(" ","")
    return reduce(aplicar_a_reduce,formatted_string,0)

print(count_characters_no_lambda('Haciendo los ejercicios de Python'))
