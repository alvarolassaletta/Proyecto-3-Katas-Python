#Genera una función que, al recibir una frase, devuelva una lista con la longitud de cada palabra. Usa la función map().

#con map  y lambda
def each_word_len (some_phrase):
    """
        Convierte la frase en una lista en la que cada uno de los elementos sera una palabra
        y devuelve  una lista con la longitud de cada una de las palabras de la lista

        Args:
        some_phrase (str): frase a convertir

        Returns:
        list:la lista con la longitud de cada una de las palabras 

    """
    if not isinstance(some_phrase,str):
        return 'La funcion debe recibir texto, una frase,una palabra,etc. '
   
    mapped_result= map(lambda word:  len(word),some_phrase.split())
    return list(mapped_result)


string_arg= '“Two there should be; no more, no less. One to embody the power, the other to crave it. The Rule of Two.”'
string_arg_beta='Haciendo ejericicos de Python'
print(each_word_len(string_arg))
print(each_word_len(string_arg_beta))


# con map pero sin función lambda 

def get_len(word):
    return len(word)

def each_word_len_no_lambda (some_phrase):
    mapped_result=map(get_len,some_phrase.split())
    #las funciones a map ( y filter) se pasan como referencia. Sin parentesis ni argumentos 
    return list(mapped_result)


print(each_word_len_no_lambda(string_arg))
