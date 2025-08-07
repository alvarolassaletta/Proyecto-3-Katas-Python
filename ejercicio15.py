#Crea una función lambda que sume 3 a cada número de una lista dada.

from random import randint 

#lista de 20 numeros entre 0 y 100
number_list= [randint(0,100) for i in range(0,20)]
print(f'Lista de numeros sin realizar suma alguna {number_list}')

#función lambda que suma 3 a los numeros de una lista 
#number_list es el parametro 
sum_3_lambda= lambda number_list: [number +3 for number in number_list]
print(f'Lista de numeros tras la suma {sum_3_lambda(number_list)}')
