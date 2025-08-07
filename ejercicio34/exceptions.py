class NoBranchesException(Exception):
    """ 
        Excepcion personalizada  para  el supuesto de que la lista de ramas esta vacia 
    """
    def __init__(self,message):
        """
            Constructor de la excepción 

            Args:
                message (str): Mensaje que describe la excepción.
        """
        
        super().__init__(message)


