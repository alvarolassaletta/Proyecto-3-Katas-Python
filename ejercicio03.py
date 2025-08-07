
#Escribe una función que tome una lista de palabras y una palabra objetivo como parámetros. La función debe devolver una lista con todas las palabras de la lista original que contengan la palabra objetivo.

revenge_of_the_sith_opening= """
    War! The Republic is crumbling under attacks by the ruthless Sith Lord, Count Dooku. There are heroes on both sides. Evil is everywhere. In a stunning move, the fiendish droid leader, General Grievous, has swept into the Republic capital and kidnapped Chancellor Palpatine, leader of the Galactic Senate. As the Separatist Droid Army attempts to flee the besieged capital with their valuable hostage, two Jedi Knights lead a desperate mission to rescue the captive Chancellor…
"""

cleared_opening= revenge_of_the_sith_opening.replace('\n'," ").strip()
#limpiamos la cadena de saltos de linea con replace y eliminamos los espacios en blanco al principio  y al final 
#si no se realiza esta paso al utilizar splip, aparecen los saltos de linea como elementos de la lista 

opening_list= cleared_opening.split(" ")


def matching_words (word_list, targetted_word):
    """
        Funcion que compara una palabra  o patron con las palabras de una lista
        y devuelve una lista con las palabras que contengan  la palabra o el patrón

        Args:
            word_list:(list) lista de palabras
            targetted_word:(str) patron o palabra a buscar 
        
        Returns:
            list: lista de palabras que contengan al patrón

    """
    
    if not isinstance(word_list,list):
        return 'No se ha pasado una lista'
    if not isinstance(targetted_word,str):
        return 'El patrón buscado debe ser un string'

    matching_word_list= []
    for word in word_list:
        if targetted_word in word:
            matching_word_list.append(word)
    return matching_word_list

try:
    matching_words_list = matching_words(opening_list,'is')
    print(matching_words_list)
except(AttributeError):
    print('Debe pasarse una lista y un string como argumentos')
except Exception:
    print('Error inesperado')


##Utilza  una funcion  normal y list comprehension 

def matching_words_beta (word_list, targetted_word):
    return [word for word in word_list if targetted_word in word]

print(matching_words_beta(opening_list,'leader'))