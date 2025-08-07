#Escribe una función que tome una lista de nombres de mascotas como parámetro y devuelva una nueva lista excluyendo ciertas mascotas prohibidas en España. La lista de mascotas a excluir es ["Mapache", "Tigre", "Serpiente Pitón", "Cocodrilo", "Oso"]. Usa la función filter().

pets = [
    "Perro",
    "Gato",
    "Hámster",
    "Conejo",
    "Pez Betta",
    "Perico",
    "Iguana",
    "Tortuga",
    "Mapache",          
    "Tigre",           
    "Serpiente Pitón",  
    "Cocodrilo",      
    "Oso",              
    "Hurón",
    "Chinchilla",
    "Camaleón",
    "Loro Amazónico",
    "Erizo Pigmeo Africano",
    "Axolote",
    "Tarántula"
]
banned_pets= [
    "Mapache", 
    "Tigre", 
    "Serpiente Pitón", 
    "Cocodrilo",
      "Oso"
]

#Con funciones lambda 
def filter_banned_pets (banned_pets,list_of_pets):
    """
        Función que filtra de una lista de mascotas ciertos animales  no permitidos
        La función  tiene que recibir dos listas 
        
        Args:
        banned_pets (list):  lista de animales no permitidos
        list_of_pets (list): lista de mascotas a filtrar

        Returns:
        list: lista de mascotas permitidas 
    """
    if not  isinstance(banned_pets,list) and not isinstance(list_of_pets,list):
        raise TypeError('La funcion debe recibir dos listas')

    return list(filter(lambda pet: pet not in banned_pets,list_of_pets))


try:
    print(filter_banned_pets(banned_pets,pets))
    #['Perro', 'Gato', 'Hámster', 'Conejo', 'Pez Betta', 'Perico', 'Iguana', 'Tortuga', 'Hurón', 'Chinchilla', 'Camaleón', 'Loro Amazónico', 'Erizo Pigmeo Africano', 'Axolote', 'Tarántula']
except TypeError as e:
    print(f'Error: {e}')
except Exception as e:
    print(f'Error: {e}')

