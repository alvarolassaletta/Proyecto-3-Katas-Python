#Crea una función que calcule el promedio de una lista de números.

from functools import reduce 
from random import randint

def create_list_of_numbers(number_of_elements):
    """
        Crea una lista de numeros  enteros aleatorios entre 1 y 30, cuya 
        longitud  viene representada por number_of_elements.

        Args: 
        number_of_elements (int): cantidad de numeros de la lista 
        
        Returns:
        list: Una lista de números enteros aleatorios entre 1 y 30

    """
    return [randint(1,30) for i in range(0,number_of_elements)]


def get_average(numbers):
    """
        Calcula el promedio de una lista de números.
        
        Args:
        numbers (list): lista de numeros

        Returns:
        float: El promedio de la lista de números
    """
    
    return reduce(lambda accumulator, number: accumulator+number, numbers) /len(numbers)

list_of_numbers= create_list_of_numbers(20)
print(list_of_numbers)
print(f'La media de la lista de numeros es {get_average(list_of_numbers)}')
