#Dada una lista de números, obtén una nueva lista con el doble de cada valor. Usa la función map().

number_list = list(range(1,51))

double_number_list= list(map(lambda number: number*2,number_list))
print(double_number_list)