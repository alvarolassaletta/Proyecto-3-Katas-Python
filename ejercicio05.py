import random
#random.randint para numeros enteros 
#random.uniform para numeros decimales 

#random.randint(inicio,final) se genera un numero entero entre el inicio y el final. Se incluyen ambos.
#random.uniform(inicio,final) se genera un numero decimal entre el inicio y el final. Se incluyen ambos 

def create_score_list_comprehensioned ():

    """
        Una funcion para crear la lista de notas decimales comprendidas entre 0 y 10

        Returns:
            list: La lista con las notas 
    """
    score_list= [round(random.uniform(0,10),2)for number in range(0,15)]
    return score_list

#print(create_score_list_comprehensioned())

def get_student_assessment(scores, pass_score=5):
    """
        Función que calcula  nota media y devuelve la calicacion final

        Args:
            scores (list): lista de calificaciones
            pass_score(int,opcional): nota minima para aprobar 
        
        Returns:
            tuple: calificación final y media 

    """
    total=0
    average=0
    assessment = []
   
    for score in scores: 
        total+=score

    average=round(total /len(scores),2)
    
    assessment.append(average)
    if average>=pass_score:
        assessment.append('Aprobado')
    else:
        assessment.append('Suspenso')
    
    return tuple(assessment)

print(get_student_assessment(create_score_list_comprehensioned()))
#usamos el valor por defecto del parametro pass_score
