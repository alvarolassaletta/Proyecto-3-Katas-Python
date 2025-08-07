##Genera un programa que nos indique si es de noche, de día o de tarde según la hora proporcionada por el usuario.

import datetime

#Pedimos la hora 
def get_user_hour():
    """
        Pide una hora al usuario  entre 00 y 23 y valida que este dentro de rango 
        Si la conversion a int falla, genera ValueError
        
        Returns 
        int: una hora entre 00 y 23
    """
    correcto= True
    while correcto:
        try:
            user_hour= int(input('Introduce una hora entre 00 y 23. Solo la hora'))

            if user_hour >=0 and user_hour <=23:
                correcto = False

        except ValueError:
            print('La hora debe ser un numero entero entre 0 y 23')

    return user_hour

##hay que capturar value error por si el usuario introduce un valor que no se peude convertir  int. Si introduce por ejemplo un string 

    
def get_user_minute():
    """
        Pide un minuto al usuario  entre 00 y 59 y valida que este dentro de rango.
        Si la conversión a int falla, genera ValueError.

        Returns:
        int: el minuto entre 0 y 59
    """
    correcto= True
    while correcto:
        try:
            user_minute=int(input('Introduce el minuto. Debe estar entre 00 y 59'))

            if user_minute >= 0 and user_minute <=59:
                correcto=False

        except ValueError:
            print('El minuto debe ser un número entero entre 0 y 59')

       
    return user_minute


def build_user_time():
    """
        Crea un objeto datetime.time  con hora y minuto usando valorres introducidos por el usuario.
        Para obtener la hora  y el minuto  se llama respectivamente a get_user_hour() y get_user_minute()

        Returns: 
        datetime.time: Objeto  que representa la hora y el minuto 

    """
    hour=get_user_hour()
    minute=get_user_minute()
    user_time = datetime.time(hour,minute)
    
    return user_time



def classify_time(user_time):

    """  
        Clasifica un objeto datetime.time  en mañana, tarde o noche.
        Toma un objeto datetime.time y devuelve si se encuadra en la mañana, tarde o noche

        Args:
        user_time(datetime.time): la hora y el minuto  a clasificar. 
        Para crear el objeto se  habra que usar la funcion build_user_time

        Returns:
        str: Devuelve mañana, tarde o noche en funcion de en que periodo encaje la hora. 
    """
    #creamos objetos datetime.time  para hacer la comparacion 
    morning_beginning=datetime.time(6,00) 
    morning_end= datetime.time(11,59)
    afternoon_beginning=datetime.time(12,00)
    afternoon_end= datetime.time(21,59)

    if user_time >= morning_beginning and  user_time <=morning_end:
        return 'mañana'
    if user_time >=afternoon_beginning and user_time <=afternoon_end:
        return 'tarde'
    
    else:
        return 'noche'

try:
    user_time= build_user_time()
    print(f'La hora {user_time} corresponde a la {classify_time(user_time)}. ')

except Exception as e:
    print(f'Error inesperado: {e}')
