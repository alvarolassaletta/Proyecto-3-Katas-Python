
#Escribe una función que tome dos parámetros: figura (una cadena que puede ser "rectangulo", "circulo" o "triangulo") y datos (una tupla con los datos necesarios para calcular el área de la figura).

import math

def validate_figure(figure):
    """
        Comprueba si la figura  es una de las admitidas  y reliza una 'formateo' mínimo  con lower y strip

        Args:
        figure (str): figura a  validar

        Returns: 
        str: la figura válida en formato cadena
    """
    figures= ['rectangulo','circulo','triangulo']
    figure= figure.lower().strip()
    if figure in figures:
        return figure
    else: 
        raise ValueError(f'{figure}: figura no válida')

def work_out_figure_area(figure,*data):
    """
        Función para calcular el área de una figura. Usa *args para recibir los valores necesarios para 
        las operaciones y  'unpacking' de tuplas para extraerlos.

        Args:
        -figure (str): tipo de figura. Debe ser rectángulo, círculo o cuadrado
        -*data (int o float): los valores numéricos necesarios para calcular el área. 
            rectángulo: base y altura (dos valores)
            círculo:  radio  (un valor)
            triángulo: base y altura (dos valores)
        
        Returns:
        int o float: El área de la figura.

    """
    match figure:
        case 'rectangulo':
            width, height = data 
            width=float(width)
            height=float(height)
            area = width * height
            return area
    
        case 'circulo':
            radius,= data
            radius=float(radius)
            area =  math.pi * (radius**2)
            return area
        case 'triangulo':
            base,height = data
            base = float(base)
            height = float(height)
            area = (base * height ) / 2 
            return area
        case _:
            raise ValueError(f'{figure}: figura no válida')
     

try:

    print(work_out_figure_area(validate_figure('circulo'),5.15))
    print(work_out_figure_area(validate_figure('rectangulo'),5,15))
    print(work_out_figure_area(validate_figure('triangulo'),10,20))
    #print(work_out_figure_area(validate_figure('hexagono'), 45,67))
    #print(work_out_figure_area(validate_figure('rombo'),5,10))
    #print(work_out_figure_area(validate_figure('circulo'),40,78))
    print(work_out_figure_area(validate_figure('rectangulo'),10,'10'))
    print(work_out_figure_area(validate_figure('triangulo'),50,'20'))

except ValueError as e:
    print(f'Error. {e}')
except TypeError as e:
    print('Argumento inválido')
    print(f'Error. {e}')
except Exception as e : 
    print(f'Error: {e}')
                
