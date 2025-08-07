#Crea una función que convierta una variable en una cadena de texto y enmascare todos los caracteres con el carácter '#' excepto los últimos cuatro.

def mask_variable(some_variable):
    """ 
        Toma una variable y convierte su conventido en string. En Python casi cualqueir tipo de dato se puede   convertir a string. Sustituye todos los caracteres menos los últimos 4 por el caracter #.

        Args:
        some_variable (any): la varible a enmascarar.

        return:
        str: una cadena enmascarada. 
    """

    some_variable_string = str(some_variable).strip()
    all_characters_but_last_four = some_variable_string[0:-4]
    string_masked=(len(all_characters_but_last_four)*'#') + some_variable_string[-4:]
    return  string_masked


#pasamos un int 
print(mask_variable(123456789))
######6789

#pasamos una lista 
print(mask_variable([1,2,5,6,]))
#########, 6]

#pasamos un string 
print(mask_variable('Este es el ejercicio 29'))
####################o 29

#pasamos una tupla 
print(mask_variable((11,21,32,43,54,65,76,86,98)))

#pasamos un diccionario
print(mask_variable({'name':'Alvaro','country':'Spain','city':'Madrid'}))