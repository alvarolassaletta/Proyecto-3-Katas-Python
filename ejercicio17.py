#Crea una función que tome una lista de dígitos y devuelva el número correspondiente. Por ejemplo, [5,7,2] corresponde al número 572. Usa la función reduce().

from functools import reduce


def turn_digit_list_into_number(list_of_numbers):

    formatted_list= [str(number) for number in list_of_numbers]
    return int(reduce(lambda x, y: x + y ,formatted_list))

print(turn_digit_list_into_number([5,7,2]))
#572
print(turn_digit_list_into_number([12,3,4,56,78,0]))
#123456780


##Formas alternativas 
## 1. No necesitas el 'formateo' previo de la lista. Puedes hacer la conversión
# dentro de la función lambda  int(reduce(lambda x,y: str(x)+str(y),list_of_numbers))

##2. En vez de manejar strings, puedes multiplicar x *10. Luego sumas y
#reduce(lambda x, y : x * 10 + y, list_of_numbers)
