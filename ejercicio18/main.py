from student import Student
from functions import generate_age,generate_grade,generate_name
from data import student_names

def create_student_list(number_of_students):
   """
      Crea y devuelve  una lista de estudiantes en la que cada estudiante es un  diccionario.
      Primero se crea una instancia de Student y por medio de setters y funciones se da 
      valor  a los atributos. 
      Se convierte la instancia en diccionario y se añade a la lista.

      Args:
      number_of_students (int): Número de estudiantes a crear.

      Returns: 
      list: lista en la que cada elemento es un diccionario que representa un estudiante

   
   """
   student_list = []
   for i in range(0,number_of_students):
      student=Student()
      student.set_name(generate_name(student_names) )
      student.set_age(generate_age())
      student.set_grade(generate_grade())
      student_list.append(student.to_dict())
   
   return student_list
    
print(f'Lista de estudiantes {create_student_list(10)}')

def filtering_students (list_of_students,threshold):
    """
        Toma una lista de diccionarios representando estudiantes  y los filtra  en funcion de una determinada nota de corte.

        Args:
        list_of_students (list): lista de estudiantes.Se espera que cada elemento de la lista sea un diccionario.
        threshold (float): nota de corte para filtrar estudiantes.

        Returns: 
        list: lista de estudiantes que con una nota superior a la  nota de corte.

    """
    filtered_result = filter(lambda student: student['grade']>=threshold, list_of_students  )
    return list(filtered_result)

print(f'Estudiantes con nota igual o superior a 9: {filtering_students(create_student_list(10), 9)}')

