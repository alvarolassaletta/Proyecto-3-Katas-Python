#Escribe una función que reciba una cadena de texto como parámetro y devuelva un diccionario con las frecuencias de cada letra en la cadena. Los espacios no deben ser considerados.

def letter_frequency (some_string):
    """
        Funcion que determina las frecuencias de cada letra en una cadena y devuelve un dicionario

        Args:
        some_string (str): La cadena de texto a analizar

        Returns:
        dict: El diccionario con los caracteres como keys y las frecuencias como valores
    """

    letter_frequency_dict={}

    if not isinstance(some_string,str):
        return 'Error: la funcion debe recibir  texto'

    for character in some_string.lower().replace(" ",""):
        #eliminamos los espacios en blanco  de la cadena

        if character not in letter_frequency_dict:
            letter_frequency_dict[character]=1
        else:
            letter_frequency_dict[character]+=1

    return letter_frequency_dict

try:
    print(letter_frequency('Hace un día nublado'))
except (TypeError,ValueError):
    print('Error: la funcion debe recibir texto')
except Exception:
    print('Error en la ejecución de la función')



