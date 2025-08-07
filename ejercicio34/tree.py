from exceptions import NoBranchesException

class Tree:
    """Clase que representa un arbol """

    def __init__(self,tree_trunk=1):
        """

        Constructor de la clase Tree

        Args:
        tree_trunk (int,opcional): el tronco del árbol con su altura.Por defecto la altura es 1
        """
        self.tree_trunk=tree_trunk
        self.branches=[]
        

    def grow_tree_trunk(self):
        """
            Metodo para hacer crecer el tronco en una unidad
            
            Returns 
            int: la altura del tronco
        """
        self.tree_trunk +=1
        return self.tree_trunk

    def new_branch(self):
        """
            Añade  una rama a la lista de ramas. Cada rama sera un diccionario con dos claves
            'number':numero de rama, 'length': longitud de la rama 
        """
        self.branches.append({'number':len(self.branches)+1, 'length':1})
        print('Rama añadida')
    
    def grow_branches(self):
        """
            Hace crecer todas las ramas en una unidad.
            Comprueba si la lista de rama esta vacia, en cuyo caso lanza una excepcion NoBranchesException
        """

        ##si la lista de ramas no esta vacia 
        if self.branches:
            for branch in self.branches:
                branch['length']+=1

        else:
            raise NoBranchesException('El árbol no tiene ramas todavía. Crea una rama  antes de hacerlas crecer')
        
        print('¡Han crecido las ramas!')

    def chop_branch_off (self,number):
        """ 
            Elimina un rama concreta de la lista de ramas .
            Comprueba si la lista de  ramas, esta vacia, en cuyo caso, genera una excepción personalizada
            Si  la posición indicada es válida, elimina la rama de la lista de ramas. 
            
            Args:
            number(int):posición de la rama a eliminar. Dentro de la función se le restara 1 para que coincida 
            con el index.

            
        """
        #si la lista de ramas esta vacía
        if not self.branches:
            raise NoBranchesException('El árbol no tiene ramas todavía')

        if  number <=len(self.branches) and number >0:
            chopped_branch= self.branches.pop(number-1)

            return f'Rama eliminada {chopped_branch}'
        else:
            raise ValueError(f'No existe la rama número{number}')
        
    def tree_information(self):
        """
            Muestra información del  objeto
        """
        return f'Altura del tronco: {self.tree_trunk}, Numero de ramas: {len(self.branches)}, Longitudes de las ramas: {self.branches} '


