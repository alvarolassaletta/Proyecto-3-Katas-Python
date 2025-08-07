#Escribe un programa que pida al usuario dos números e intente dividirlos. Si el usuario ingresa un valor no numérico o intenta dividir por cero, maneja esas excepciones de manera adecuada y muestra un mensaje indicando si la división fue exitosa o no.
#


def divide_numbers(num1,num2):
    """
    Función que divide dos numeros 
    Args:
        num1(int o float): un numero entero o decimal.Dividendo
        num2(int o float): numero entero o decimal. Divisor
    
    Returns: 
        float: Coeficiente de la división
    """
    return num1/num2

try:

    user_name1= float(input('Introduce un número'))
    user_name2= float(input('Introduce otro número'))

    divide_numbers(user_name1,user_name2)

except (ValueError,TypeError):
    print('Error. Debe introducir numeros enteros o decimales')
except ZeroDivisionError:
    print('Error en la division.  No se puede dividir por cero')
except Exception:
    print('Error inesperado')
else: 
    print('Division existosa')