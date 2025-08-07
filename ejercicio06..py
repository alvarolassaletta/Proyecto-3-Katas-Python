#Escribe una función que calcule el factorial de un número de manera recursiva.

def work_out_factorial(number):
    """
        Calcula al factorial de un numero dado

        Args:
        number(int): El numero  respecto del  cual se quiere calcular el factorial
    
        Returns:
        int: El factorial del numero dado
    """
    if number==0:
        return 1
    return  number* work_out_factorial(number-1)

print(work_out_factorial(5))