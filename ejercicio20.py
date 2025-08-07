#Para una lista con elementos de tipo integer y string, obtén una nueva lista solo con los valores int. Usa la función filter().

def get_int_from_mixed_list(mixed_list):
    """
        Toma una lista que contiene elementos de  tipo integer y string y devuelve una lista solo con los valores int.

        Args:
        mixed_list (list): lista que contiene elementos de tipo integer y string.

        Returns:
        list: lista con solo los valores int.
    """
    if not isinstance(mixed_list, list):
        raise TypeError("La función solo acepta listas como argumento")
    
    filtered_result= filter(lambda element: isinstance(element,int), mixed_list)
    return list(filtered_result)

try:
    print(get_int_from_mixed_list([42, "hola", 7, "mundo", 100, "python"]))
    #[42, 7, 100]


    name_age = [
        "Luke Skywalker", 19,
        "Leia Organa", 19,
        "Han Solo", 32,
        "Darth Vader", 45,
        "Obi-Wan Kenobi", 57,
        "Yoda", 900,
        "Rey", 19,
        "Kylo Ren", 29,
        "Padmé Amidala", 27,
        "Anakin Skywalker", 22
    ]
    print(get_int_from_mixed_list(name_age))
    #[19, 19, 32, 45, 57, 900, 19, 29, 27, 22]

except TypeError as e:
    print(f'Error: {e}')