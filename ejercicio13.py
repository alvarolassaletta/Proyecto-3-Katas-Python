#Genera una función que, para un conjunto de caracteres, devuelva una lista de tuplas con cada letra en mayúsculas y minúsculas. Las letras no pueden estar repetidas. Usa la función map().

#Hago la  funcion con map con lambda, con map sin lambda  y sin map

#SIN MAP 

def letter_upper_lower_no_map(text):
    """  
        Funcion que toma un string, lo 'formatea'  con replace y lower,  lo convierte en set y devuelve una lista de tuplas en la que cada tupla contine un carácter del string, tanto en mayúsculas como en minúsculas.

        Args:
            text:(str): el string a manipular. 

        Returns:
            list: Lista de tuplas ordenada alfabeticamente.
                Cada tupla contiene los caracteres del string en mayúscula y minúscula.
    
    """
    letter_upper_lower=[]
    formatted_text = set(text.replace(" ","").lower())
    print(formatted_text)
    # replace  y lower lo dejan asi: estoyescribiendo
    #convierto a minusculas pra que los caracteres no se repitan
    #tras la conversion en set  resulta algo asi. Los set no son ordenados
    #{'r', 's', 'o', 'e', 'n', 'c', 'b', 't', 'i', 'y', 'd'}

    for item in formatted_text:
        letter_upper_lower.append((item.upper(),item.lower()))
        #recorremos el set  y añadimos a la lista tuplas con las letras
    
    return sorted(letter_upper_lower)

print(letter_upper_lower_no_map('Estoy escribiendo'))
#[('B', 'b'), ('C', 'c'), ('D', 'd'), ('E', 'e'), ('I', 'i'), ('N', 'n'), ('O', 'o'), ('R', 'r'), ('S', 's'), ('T', 't'), ('Y', 'y')]

    
#CON MAP

def letter_upper_lower (text):
    """
        Funcion que hace lo mismo que la anterior pero usa el metodo map como pide el ejercicio.

        Args:
            text(str): texto a manipular.
        Returns:
            list(): Lista  de tuplas ordenada alfabeticamente. 
                    Cada tupla contiene los caracteres del string en mayúscula y minúscula.
    """
    mapped_result= map(lambda character: (character.upper(),character.lower()), set(text.replace(" ","").lower()))
    return  sorted(list(mapped_result))

print(letter_upper_lower('Estoy escribiendo'))
#[('B', 'b'), ('C', 'c'), ('D', 'd'), ('E', 'e'), ('I', 'i'), ('N', 'n'), ('O', 'o'), ('R', 'r'), ('S', 's'), ('T', 't'), ('Y', 'y')]



#CON MAP PERO SIN FUNCIONES LAMBDA

def  return_character_tuple(character):
    """
        Funcion  que toma un carácter y  devuelve una tupla  con el caracter en mayúscula y minúscula.
        El objetivo de la funcion es pasarsela a map  para que la aplique a cada elemento del  iterable.
        
        Args
        character(str): carácter de entrada.

        Returns:
        tuple: una tupla con el carácter en mayúscula y minúscula.

    """
    return ((character.upper(),character.lower()))

def letter_upper_lower_no_lambda(text):
    """ 
        Hace lo mismo que letter_upper_lower pero no usa una funcion lambda.

        Args:
        text(str):String a manipular.

        Returns: 
        list: lista de tuplas ordenada alfabéticamente.  
            Cada tupla contiene el carácter tanto en mayúsculas como en minúsculas 

    """
    mapped_result=map(return_character_tuple,set(text.replace(" ","").lower()))
    return sorted(list(mapped_result))


print(letter_upper_lower_no_lambda('Estoy escribiendo'))
#[('B', 'b'), ('C', 'c'), ('D', 'd'), ('E', 'e'), ('I', 'i'), ('N', 'n'), ('O', 'o'), ('R', 'r'), ('S', 's'), ('T', 't'), ('Y', 'y')]
     

