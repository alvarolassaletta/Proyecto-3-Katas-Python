#Crea una función lambda que filtre los números impares de una lista dada.

#generamos uan lista de numeros del 0 al 19
number_list =list(range(0,20))

#funcion lambda filtra los numeros impares de una lista 
filtering_lambda= lambda number_list:[number for number in number_list if number%2!=0]

#llamamos a la función y mostramos el resultado
print(filtering_lambda(number_list))