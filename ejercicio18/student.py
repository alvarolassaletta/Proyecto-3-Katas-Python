class Student:
    """
        Estudiante con nombre, edad, y nota

        Attributes:
        name (str): nombre del estudiante
        age(int): edad del estudiante
        grade(float):nota del estudiante

    """
    def __init__(self, name=None, age=None, grade=None):
        #uso un valor por defecto para cada atributo porque el valor se lo voy a dar por o de los setters y funciones

        self.name=name
        self.age=age
        self.grade=grade

    def set_name(self,name):
        self.name=name
    def set_age(self,age):
        self.age=age
    def set_grade(self,grade):
        self.grade=grade
    
    def to_dict(self):
        """
            Método que convierte  una instancia en un diccionario 

            Returns:
            dict: Diccionario con los atributos del estudiante
        """
        return{ 'name':self.name,
               'age':self.age,
               'grade':self.grade
        }
