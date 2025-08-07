#Crea una función que determine si dos palabras son anagramas, es decir, si están formadas por las mismas letras pero en diferente orden.

def check_anagram(word_1,word_2):
    """
        Comprueba si dos  palabras son anagramas

        Args:
            word_1(str):  primera palabra
            word_2(str):  segunda palabra 
        
        Returns:
            bool: Devuelve True o False en funcion de si  las palabras son anagramas o no 
    """
    word1_formatted= sorted(word_1.lower().strip())
    word2_formatted= sorted(word_2.lower().strip())
    return word1_formatted ==word2_formatted

try:
    if check_anagram('amor','roma'):
        print('Las palabras son anagramas')
    else: 
        print('las palabras no son anagramas')

except (TypeError,ValueError,AttributeError):
    print('Los argumentos deben ser cadenas de texto')
except Exception as e:
    print(f'Error inesperado: {e}')
else:
    print('Comprobacion realizada')


