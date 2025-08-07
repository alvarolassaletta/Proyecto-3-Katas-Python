#Escribe un programa que pida al usuario que introduzca su edad. Si el usuario ingresa un valor no numérico o un valor fuera del rango esperado (por ejemplo, menor que 0 o mayor que 120), maneja las excepciones adecuadamente.

#Creamos una excepcion personalizada 
class InvalidAge(Exception):

    def __init__(self,message):
        super().__init__(message)


def get_user_age():
    """
        Devuelve la edad introducida por el usuario
        Si la edad no esta dentro de rango lanza una excepcion personalizada 

        Retuns:
        int: la edad introducida por el usuario

    """
    user_age = int(input('Introduce tu edad: '))
    if user_age <0 or user_age >120:
        raise InvalidAge('La edad debe estar comprendida entre 0 y 120')
    return user_age


try:
    print(f'Edad del usuario: {get_user_age()}')
except ValueError:
    print('La edad no es válida. Debe ser un numero entero')
except InvalidAge as e:
    print(f'Error: {e}')

