#Dada una lista numérica, obtén el producto total de los valores. Usa la función reduce().
from functools import reduce
from random import randint

#generamos  una lista de  numeros enteros  entre 1 y 30
def create_list_of_numbers(number_of_elements):
    """
        Crea una lista de numeros  enteros aleatorios entre 1 y 30

        Args: 
        number_of_elements (int): cantidad de numeros de la lista 
        
        Returns:
        list: Una lista de números enteros aleatorios entre 1 y 30

    """
    return [ randint(1,30) for i in range(0,number_of_elements)]


def get_total(list_of_numbers):
    """ 
        Toma una lista de numeros y devuelve el producto total  de  los elementos de la lista.
    
        Args: 
        list_of_numbers (list): lista de numeros 

        Returns: 
        int o  float: producto total de los elementos de la lista
    """
    #si la lista esta vacia, la funcion  devuelve 0
    if not list_of_numbers:
        return 0
    return reduce(lambda number1,number2: number1*number2, list_of_numbers)


print(f'Producto total : {get_total(create_list_of_numbers(10))}')




