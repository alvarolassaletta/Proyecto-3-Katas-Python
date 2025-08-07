#Crea una función que solicite al usuario ingresar una lista de nombres y luego un nombre para buscar en esa lista. Si el nombre está en la lista, imprime un mensaje indicando que fue encontrado; de lo contrario, lanza una excepción.

def find_name_in_user_list():
    """
        Pide al usuario que introduzca una lista de nombres separados por comas  y un nombre
        y comprueba si el nombre esta en la lista.
        Convierte la lista de nombres en una estructura de tipo list mediante split 
        Cada nombre de la lista y el nombre a buscar tendran sl mismo formato: Minúsculas y sin espacios.
        

        Returns:
            str: un mensaje indicando si el nombre  fue o no encontrado
    """

    try:
        user_list=(input('Introduce una lista de nombres separados por comas')).split(',') 
        user_list_formatted= [name.lower().strip() for name in user_list]
        name= input('Introduce un nombre').lower().strip()
        name_index= user_list_formatted.index(name)

    except ValueError:
        return f'El nombre {name} no esta en la lista'
    else:
        return f'El nombre {name} fue  encontrado en indice {name_index}'

print(find_name_in_user_list())

