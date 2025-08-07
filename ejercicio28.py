#Crea una función que busque y devuelva el primer elemento duplicado en una lista dada.

def get_duplicated_element(given_list):
    """
        Busca y devuelve el primer elemento duplicado en una lista dada.

        Args:
        given_list (list): lista de elementos 

        Returns:
        int,float o string:  el primer elemento repetido
        None:  si hay ningun elemento repetido devuelve none

    """
    elements_set= set()
    for element in given_list:
        if element not in elements_set:
            elements_set.add(element)
        else: 
            return element
#si no esta en el set,  lo metes. Si ya esta, lo devuelves porque se trata del primer elemento repetido 


star_wars_planets  = [
     "Naboo", "Coruscant", "Dagobah", "Hoth",
    "Tatooine", "Endor", "Tatooine", "Mustafar", 
    "Kashyyyk","Felucia","Muunilinst","Alderaan"
]

print(f'El primer elemento duplicado de la lista es {get_duplicated_element(star_wars_planets)}')

numbers = [7, 3, 2, 9, 7, 4, 3, 8, 1, 5, 4, 2, 6, 5, 2, 5]

print(f'El primer elemento duplicado de la lista es {get_duplicated_element(numbers)}')