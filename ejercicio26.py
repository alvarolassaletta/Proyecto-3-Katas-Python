#rea una función lambda que calcule el resto de la división entre dos números dados.

remainder =  lambda dividend,divisor: dividend % divisor

correcto=True
while correcto:
    try:
        dividend = float(input('Introduce el dividendo: '))
        divisor = float(input('Introduce el divisor: '))

        print(f'Resto de dividir {dividend} entre {divisor}: {remainder(dividend, divisor)}')

    except ZeroDivisionError:
        print('El divisor no puede ser 0. No se puede dividir por 0')
        print('Prueba otra vez')

    except ValueError:
        print('Debes introducir numeros decimales o enteros')
        print('Prueba otra vez')
    
    else:
        correcto=False
        print('Division existosa')

