class NoAccountException(Exception): 
    """
        Excepción  para el supuesto de que el usuario no tenga cuenta en el banco.
    """

    def __init__(self, message='El usuario no tiene cuenta en el banco'):
        super().__init__(message)
        self.message = message

class InsufficientFunds (Exception):

    """
        Excepción personalizada para el supuesto de que el usuario no tenga fondos suficientes en la cuenta.
    """

    def __init__(self,message='Fondos insuficientes '):
        super().__init__(message)
        self.message= message

class NonExistentUser (Exception):
    """
        Excepción para el supuesto de que el usuario no exista en el sistema.
    """
    def __init__ (self,message='El usuario no existe'):
        super().__init__(message)
        self.message= message
