# funciones para dar un valor a los atributos de la clase
import random

def generate_name(names):
    """
        Recibe una lista de nombres y devuelve un nombre al azar.

        Returns:
        str: nombre del estudiante. 
    """
    random_number = random.randint(0,24)
    return names[random_number]



def generate_age():
    """
        Devuelve una edad comprendida entre 18 y 65.

        Returns:
        int: edad del estudiante entre 18 y 65. 
    """
    return random.randint(18,65)

def generate_grade():
    """
        Devuelve  una nota entre 4 y 10  con dos decimales.

        Returns:
        float: una nota entre 4 y 10.
        
    """
    return round(random.uniform(4,10), 2)
