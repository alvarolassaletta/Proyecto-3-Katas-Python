#Calcula la diferencia total en los valores de una lista. Usa la función reduce().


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
    return [randint(1,30) for i in range(0,number_of_elements)]

def total_difference (numbers=[50,40,30,20,10]):
    """
        Calcula la resta acumulativa de una lista de numeros

        Args:
        numbers(list,opcional): lista de numeros
        usamos un valor por defecto

        Returns:
        int,float: resultado a la resta acumulativa

    """
    #si la lista esta vacia 
    if not numbers:
        return 0

    return reduce (lambda number1,number2:number1-number2,numbers)


list_of_numbers= create_list_of_numbers(20)
print(f'Lista de numeros: {list_of_numbers}')
print(f'Difirencia total: {total_difference(list_of_numbers)}')

##Con reduce pero sin funciones lambda 

def reduce_auxiliar(number1,number2):
    return number1-number2

def total_difference_no_lambda (numbers):
    return reduce(reduce_auxiliar,numbers)


list_of_numbers= create_list_of_numbers(20)
print(f'Lista de numeros: {list_of_numbers}')
print(f'Difirencia total sin utilizar lambda: {total_difference_no_lambda(list_of_numbers)}')
