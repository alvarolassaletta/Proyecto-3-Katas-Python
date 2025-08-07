#Genera una función que calcule la diferencia entre los valores de dos listas. Usa la función map().

list1 = [12, 25, 37, 44, 58, 63, 71, 86, 90, 105, 112, 120, 134, 145, 150]
list2 = [5, 10, 20, 30, 35, 40, 50, 60, 65, 70, 80, 85, 90, 100, 110]
print(f' Ambas tienes la misma lopngitud: lista 1: {len(list1)}, lista 2: {len(list2)}')

#Con map 
mapped_result= map(lambda number1, number2: number1 - number2 ,list1, list2)
mapped_result_list=(list(mapped_result))
print(mapped_result_list)


#