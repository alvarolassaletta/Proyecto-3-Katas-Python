
def clean_text(text):
    """Limpia el texto eliminando signos de puntuación y convirtiéndolo a minúsculas.
    
        Args:
        str: texto a limpiar

        Returns:
        str: texto 'limpio'
    """
    unwanted_characters = [".", ",", ";", ":", "-", "?", "¿", "!", "¡", "…", "_", "(", ")", "[", "]", "{", "}", "\"", "'", "/", "\\", "|", "@", "#", "$", "%", "&", "*", "+", "=", "<", ">"]

    for unwanted_character in unwanted_characters:
        text = text.replace(unwanted_character, " ")

    return text.lower().strip()

def get_option():
    """ 
        Función que asegura que las opciones introducidas sean 'contar','reemplazar'o 'eliminar'

        eturns:
        str: la opción elegida
    """
    valid_input= True
    while valid_input:
        print('\n Menu - Procesar Texto')
        print('\n Hay tres opciones para procesar el texto:')
        print('1. Contar el número de veces que aparece cada palabra')
        print('2. Reemplazar una palabra por otra')
        print('3. Eliminar una palabra del texto \n')

        try:
            user_option = int(input('Introduce una opción: 1=Contar, 2=Reemplazar, 3=Eliminar: '))
            if user_option >=1   and user_option <= 3:
                valid_input = False

                if user_option == 1:
                    return 'contar'
                elif user_option == 2:
                    return 'reemplazar'
                else:
                    return 'eliminar'
            else:
                print("La opción debe ser un número entre 1 y 3.")

        except ValueError:
            print(' Entrada no válida. Introduce un número.')

def count_words (text):
    """
        Cuenta cuantas veces aparece cada palabra en un texto

        Args:
        text (str): el texto

        Returns:
        dict: un diccionario con las palabras como keys y el número de veces que aparece como values
    """

    word_frequency={}
    for word in text.split():
        if word not in word_frequency:
            word_frequency[word]=1
        else:
            word_frequency[word]+=1
    return word_frequency

def replace_word(text, original_word, new_word):
    """
        Reemplaza una palabra por otra en un texto dado 

        Args: 
        text (str): el texto.
        original_word (str): la palabra a reemplazar.
        new_word (str): la palabra nueva.

        Returns: 
        str: texto con el reemplazo hecho.

    """
    if original_word in text:
        return text.replace(original_word, new_word)
    else:
        raise ValueError(' La palabra no se encuentra en el texto.')

def remove_word(text, word_to_remove):
    """
        Elimina una palabra dada de un texto. Para ello convierte el texto en lista, busca la palabra, la elimina
        y vuelve a construir una cadena. Si no  se encuentra la palabra, se captura un  ValueError

        Args: 
        text (str): el texto.
        word_to_remove(str): la palabra a eliminar. 

        Returns:
        str: el texto con la eliminación realizada.
    """
    word_to_remove = word_to_remove.lower().strip()
    text_list = text.split()
    
    if word_to_remove in text_list:
        text_list.remove(word_to_remove)
        return ' '.join(text_list)
    else:
        raise ValueError('La palabra no se encuentra en el texto.')

def process_text(text,option, *args):
    """
        Procesa  un texto dado de distinto modo en funciÓn de la opcion recibida. Igualmente, requiere argumentos 
        adicionales  dependiendo de la opción. 
        Si la opcion es 'contar', se llama a la funcion word_frequency. 
        Si la opcion es 'reemplazar', se llama a la funcion replace_word.
        Si la opcion es 'eliminar', se llama a la función remove_word.

        Args:
            text (str). Texto a procesar
            option (str). Opcion a realizar sobre el texto
            *args: argumentos adicionales para la funcion a llamar.
       
    """
    cleaned_text = clean_text(text)
    
    match option:
        case 'contar':
            frequency_dict = count_words(cleaned_text)
            print('\n Frecuencia de palabras:')
            for word, count in frequency_dict.items():
                print(f" {word}: {count}")

        case 'reemplazar':
            if len(args) == 2:
                original_word,new_word = args
                original_word= original_word.lower().strip()
                new_word = new_word.lower().strip()
                try:
                    result = replace_word(cleaned_text, original_word, new_word)
                    print(f'\n Texto después de reemplazar {original_word} por {new_word}:\n" {result}')
                except ValueError as e:
                    print(e)
            else:
                print(" Se requieren 2 argumentos: palabra a sustituir  y nueva palabra sustituta.")

        case 'eliminar':
            if len(args) == 1:
                word_to_remove, = args
                word_to_remove= word_to_remove.lower().strip()
                try:
                    result = remove_word(cleaned_text, word_to_remove)
                    print(f'\n Texto después de eliminación: \n {result}')
                except ValueError as e:
                    print(e)
            else:
                print("Se requiere 1 argumento: palabra a eliminar.")

        case _:
            print('Opción no válida.')



try: 
    text = 'El gato duerme en la alfombra. El perro ladra en el jardín. La gata y el perro no se llevan bien'
    user_option = get_option()
   
    if user_option== 'contar':
        process_text(text, user_option)
    
    if user_option == 'reemplazar':
        process_text(text,user_option,'gato','MAPACHE')
    
    if user_option== 'eliminar':
        process_text(text,user_option,'perro')

except ValueError as e:
    print(F'Error: {e}')

except Exception as e:
    print(f'Error: {e}')

    