"""Escribe un programa en Python que utilice condicionales para determinar el monto final de una compra en una tienda en línea, después de aplicar un descuento. 

El programa debe:
    a. Solicitar al usuario el precio original de un artículo.
    
    b. Preguntar si tiene un cupón de descuento (respuesta sí o no).

    c. Si la respuesta es sí, solicitar el valor del cupón de descuento.

    d. Aplicar el descuento al precio original, siempre que el valor del cupón sea válido (mayor a cero).

    e. Mostrar el precio final de la compra, considerando o no el descuento.

    f. Usar estructuras de control de flujo (if, elif, else) para llevar a cabo las acciones."""



def get_user_price ():
    """ 
        Pide el precio del articulo  al usuario, comprueba si es un valor válido y lo devuelve como float
        
        Returns: 
        float: el precio del artículo 
    """
    valid_input= True
    while valid_input:
        try:
            user_price = float(input("Ingrese el precio del artículo: "))
            if user_price >0:
                valid_input=False
                return user_price 
            else: 
                raise ValueError('El precio debe ser mayor que 0')
        except ValueError:
            print('El precio no es válido. Debe ser un número')
        

def check_has_discount():
    """
        Comprueba si el usuario tiene descuento y si la respuesta es una valor válido

        Returns: 
        str:  S o N depediendo de si el  usuario  tiene descuento o no 
    """
    valid_input= True
    while valid_input:
        has_discount= input('¿Tiene descuento? (S/N) ').upper().strip()
        if has_discount =='S' or has_discount == 'N':
            valid_input=False
            return has_discount
        else:
            print('A la pregunta \'¿Tiene descuento?\' debe contestar S o N')

def get_user_discount():
    """
        Pide un  descuento al usuario y comprueba si es un valor válido

        Returns
        int: porcentaje de descuento 
    """
    valid_input= True
    while valid_input:
        try:
            user_discount= int(input('Introduce el porcentaje de descuento'))
            if user_discount >0 and  user_discount <100:
                valid_input= False
                return user_discount
            else:
                raise ValueError('El descuento debe  ser mayor que 0 y menor que 100')
        
        except (ValueError,TypeError):
            print('El descuento no es válido. Debe ser un número.')

try:

    user_price =  get_user_price()
    has_discount=  check_has_discount()

    if has_discount == 'S':

        user_discount = get_user_discount()
        final_price = user_price * (1-user_discount /100)
        print(f'El precio final del artículo es {round(final_price,2)} €')

    else:
        print(f'No  se aplica descuento. Precio del artículo: {user_price} €')


except ValueError as e:
    print(f'Error: {e}')
except TypeError as e:
    print(f'Error: {e}')
except Exception as e:
    print(f'Error: {e}')

