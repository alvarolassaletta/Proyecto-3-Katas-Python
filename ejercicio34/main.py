from exceptions import NoBranchesException
from tree import Tree

try:
    #a Crear un árbol.
    lonely_tree= Tree(10)
    print(f'[a] Altura del tronco: {lonely_tree.tree_trunk}')

    #b. Hacer crecer el tronco una unidad.
    print(f'[b] Creciendo el tronco. Nueva altura:  {lonely_tree.grow_tree_trunk()}')

    #c. Añadir una nueva rama
    print('[c] Añadiendo una nueva rama...')
    lonely_tree.new_branch()

    #d. Hacer crecer todas las ramas una unidad
    print('[d] Haciendo crecer todas las ramas')
    lonely_tree.grow_branches()

    #e. Añadir dos nuevas ramas
    print('[e] Añadiendo dos nuevas ramas')
    lonely_tree.new_branch()
    lonely_tree.new_branch()

    #f.  Retirar la rama situada en la posición 2.
    print('[f] Retirando la rama en la posición 2')
    print(lonely_tree.chop_branch_off(2))

    #g. Obtener informacion sobre el árbol 
    print('[g] Mostrar información del árbol:')
    print(lonely_tree.tree_information())

except NoBranchesException as e:
    print(f'Error: {e}')
except ValueError as e:
    print(f'Error: {e}')
except Exception as e:
    print (f'Error: {e}')