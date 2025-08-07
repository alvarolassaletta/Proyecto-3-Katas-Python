#Escribe una función que reciba una lista de números y calcule su promedio. Si la lista está vacía, lanza una excepción personalizada y maneja el error adecuadamente.

from functools import reduce
from random import randint

class EmptyListException(Exception):

    def __init__(self,message):
        super().__init__(message) 


#generamos la lista de 20 numeros aleatorios entre 0 y 100 usando list comprehension 
numbers = [randint(0,100) for i in range(0,20)]

print(numbers)

def get_average(numbers):
    """
        Devuelve la media los numeros de una lista 
        Si la lista esta vacia, genera una excepcion personalizada 

        Args:
        numbers(list): Lista de numeros 

        Returns: 
        float: la media  de los números de la lista

    """
    if not numbers:
        raise EmptyListException('La lista de numeros esta vacia ')
    
    return (reduce(lambda x,y:x+y,numbers)) / len(numbers)


try:
    print(f'La media de los numeros es: {get_average(numbers)}')
except EmptyListException: 
    print(f'Error: {EmptyListException}')
except Exception as e:
    print(f'Error: {e}')

