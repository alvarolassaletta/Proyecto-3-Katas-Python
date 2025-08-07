#Crea una función que tome un nombre completo y una lista de empleados, busque el nombre en la lista y devuelva el puesto del empleado si se encuentra; de lo contrario, devuelve un mensaje indicando que la persona no trabaja aquí.
job_positions = [
    "Gerente General",
    "Asistente Administrativo",
    "Analista de Datos",
    "Desarrollador de Software",
    "Diseñador Gráfico",
    "Contador",
    "Ingeniero de Sistemas",
    "Jefe de Ventas",
    "Especialista en Marketing",
    "Recursos Humanos",
    "Atención al Cliente",
    "Técnico de Soporte",
    "Operador de Producción",
    "Supervisor de Logística",
    "Consultor de Negocios"
]
employees= [
    "Ana Martínez", "Carlos Pérez", "Lucía Gómez", "Juan Rodríguez", "María López",
    "Diego Ramírez", "Sofía Herrera", "Luis Morales", "Valentina Cruz", "Andrés Castillo",
    "Paula Torres", "Miguel Vargas", "Camila Romero", "Javier Navarro", "Fernanda Silva"
]
#creamos  lista de diccionarios en la que cada diccionario representa un empleado
employee_list = [{'name':employee.lower().strip(),'role':role.lower().strip()} for employee,role in zip(employees,job_positions)]


def find_employee (full_name,employee_list):
    """
        Toma el nombre completo de un empleado y  una lista de diccionarios y devuelve el puesto del empleado 
        si el  nombre del empleado se encuentra en la lista.
        La función  crea una lista interna  para introducir los roles de lso empleados, en el supuesto de que haya una empleado con el mismo nombre. 

        Args:
        full_name (str): nombre completo del empleado
        employee_list (list): lista de diccionarios con los empleados y sus roles

        Returns:
        str: el puesto del empleado si se encuentra en la lista, o un mensaje en caso contrario
    
    """
    full_name= full_name.lower().strip()
    employee_role=[employee['role'] for employee in employee_list if full_name in list(employee.values())]
    
    if len(employee_role)==1:
        return employee_role[0]
    elif len(employee_role) >1:
        return employee_role
    else: 
        raise ValueError(f'El empleado {full_name} no trabaja en la empresa')


try: 
    name = 'Alfredo Fernández'
    roles= find_employee(name,employee_list)

    if isinstance(roles,list):
        print(f'Hay más de un empleado con el nombre {name}. Estos son los puestos {roles}')
    else:
        print(roles)

except ValueError as e:
    print(f'Error: {e}')
except KeyError as e:
    print(f'Error de acceso: {e}')
except Exception as e:
    print(f'Error: {e}')

