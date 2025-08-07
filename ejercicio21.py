#Crea una función que calcule el cubo de un número dado mediante una función lambda.

#funcion lambda que calcula el cubo de un numero 
cube_number= lambda  number: number **3

try:
    user_name= int(input('Introduce un número: '))
    print(cube_number(user_name))

except ValueError:
    print('Debe ser un numero entero o decimal')