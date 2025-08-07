#Crea una función que retorne las palabras de una lista que comiencen con una letra en específico. Usa la función filter().

strange_words=[
    "zángano",
    "ataraxia",
    "ñáñara",
    "mamihlapinatapai",
    "desenrrollar",
    "barbiluengo",
    "cacofonía",
    "trapisonda",
    "ñaque",
    "jipiar",
    "abuhado",
    "esperpento",
    "recoveco",
    "sajuriana",
    "melifluo",
    "zurumbático",
    "vituperar",
    "desopilante",
    "estrambótico",
    "acendrado",
    "petricor",
    "inmarcesible",
    "alfeñique",
    "bodrio",
    "concupiscencia",
    "faramalla",
    "gaznápiro",
    "haragán",
    "ictericia",
    "jacarandoso",
    "léxico",
]

def find_words_beginning_by(word_list,letter):
    """ Función  que toma una lista de palabras y una letra y devuelve las palabras que comienzan  por esa letra
        
        Args:
        word_list(list):Nos aseguramos que todas la palabras de la lista estan en minusculas  y no tienen espacios en blanco ni al principio. Para ello usamos list comprehension para generar otra lista con las palabras formateadas.
        letter(str): aplicamos a letra un formateo similar que el dado a las palabras de la lista

        Returns:
        list: Lista de palabras que comienzan por la letra indicada. Ordenamos la lista alfabeticamente 
    """
    word_list=[word.lower().strip() for word in word_list]
    filtered_result= filter(lambda word: word[0]==letter.strip().lower() ,word_list)
    return sorted(list(filtered_result))

print(find_words_beginning_by(strange_words,'c'))
print(find_words_beginning_by(strange_words,'t'))
print(find_words_beginning_by(strange_words,'r'))