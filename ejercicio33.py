#Crea una función lambda que sume elementos correspondientes de dos listas dadas.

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

#Creamos la listas 
numbers_1= create_list_of_numbers(10)
numbers_2= create_list_of_numbers(10)

#mostramos las listas 
print(numbers_1)
print(numbers_2)

#funcion lambda que suma dos numeros 
sum_numbers=lambda num1,num2: num1+num2

#pasamos la funcion lambda  y las listas a map
print(list(map(sum_numbers,numbers_1,numbers_2)))
