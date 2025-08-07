#Genera una función que convierta una lista de tuplas a una lista de strings. Usa la función map().

technologies  = [
    ("Python", "Lenguaje de programación"),
    ("React", "Librería de JavaScript"),
    ("Docker", "Contenedores"),
    ("Kubernetes", "Orquestador de contenedores"),
    ("Node.js", "Entorno de ejecución"),
    ("TensorFlow", "Framework de Machine Learning"),
    ("PostgreSQL", "Base de datos relacional"),
    ("MongoDB", "Base de datos NoSQL"),
    ("AWS", "Plataforma en la nube"),
    ("Git", "Control de versiones")
]


# Map y funciones def

def  parsing_tuple (some_tuple):
    """
        Toma una  tupla y la devuelve  como string en formato clave:valor. 
        Primero se convierte la tupla en lista para poder pasarla como parametro a Join
        
        Args:
        some_tuple (tuple): Tupla con dos elementos

        Returns:
        str: Un string en formato clave:valor
    """
    return ":".join(list(some_tuple))

def parsing_list_of_tuples (list_of_tuples):
    """
        Toma una lista de suples y,mediante la aplicacion de una funcion que convierte cada tupla en string, devuelve
        una lista de strings en formato clave:valor

        Args:
        list_of_tuples(list):Lista de tuplas

        Retuns:
        list: Lista de strings en formato clave:valor
    """
    mapped_result = map (parsing_tuple,list_of_tuples)
    return list(mapped_result)

try:
    print(parsing_list_of_tuples(technologies))
except TypeError:
    print('La funcion debe recibir una lista de tuplas')



##usando  funciones lambda en map 

def parsing_list_of_tuples_lambda(list_of_tuples):
    """
        Funcion que hace lo mismo que 'parsing_list_of_tuples' pero en vez 
        de utilizar funciones 'normales' utiliza  uan  funcion lambda como parametro de map

        Args:
        list_of_tuples(list): lista de tuplas 

        Returns: 
        list: Lista de string en formato clave:valor
    """
    
    mapped_result= map(lambda some_tuple:
                    ":".join(list(some_tuple)),
                    list_of_tuples)
    return list(mapped_result)


try:
    print(parsing_list_of_tuples_lambda(technologies))
except TypeError:
    print('La funcion debe recibir una lista de tuplas')
