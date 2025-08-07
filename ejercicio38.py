
"""
    Escribe un programa que determine qué calificación en texto tiene un alumno según su calificación numérica.

    Reglas:
        0 - 69: insuficiente
        70 - 79: bien
        80 - 89: muy bien
        90 - 100: excelente
"""

def get_grade():
    """ 
       Pide  una calificación al usuario. Comprueba si es una calificación válida (número entre 0 y 100). Si no lo es, pide  otra vez hasta  que la calificación sea válida. 

       Returns 
       float: La calificación del usuario.
    
    """

    traffic_light=True
    while traffic_light:
        try:
            user_grade = float(input('Introduce una calificacion entre 0 y 100:  '))

            if user_grade >=0 and user_grade <=100:
                traffic_light=False
                return user_grade
            else: 
                print('La calificación debe ser un numero entre 0 y 100. Prueba otra vez')
        except ValueError:
            print('La calificación debe ser un numero entre 0 y 100. Prueba otra vez')


def get_evaluation (grade):
    """
        Devuelve una  evaluación  en texto según la calificación númerica introducida

        Args: 
        grade(float): una calificación entre 0 y 100.

        Returns: 
        str: mensaje de evaluación.
    """

    if grade <=69:
        return 'Insuficiente'
    elif grade <=79:
        return 'Bien'
    elif grade <=89:
        return 'Muy bien'
    else:
        return 'Excelente'

user_grade = get_grade()

print(f'La evaluacion para la nota {user_grade} es: {get_evaluation(user_grade)}')