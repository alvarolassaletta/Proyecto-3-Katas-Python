from exceptions import NoAccountException,NonExistentUser,InsufficientFunds

class BankUser:
    """
        Clase que representa a un cliente de un banco. Se incluyen operaciones básicas  sobre la cuenta como  depositar y retirar fondos y realizar transferencias.
    """

    def __init__ (self,name,balance,has_account=False):
        """
            Constructor de la clase BankUser

            Args:
            name (str): Nombre del cliente
            balance (float): Saldo inicial de la cuenta
            has_account (bool): Indica si el cliente tiene una cuenta en el banco (default=False)
        """
        self.name=name
        self.balance=balance
        self.has_account= has_account
    
    def withdraw_amount (self,amount):
        """
            Método para retirar dinero de la cuenta. Si el usuario no tiene cuenta, lanza una excepción.

            Args:
            amount (float): Monto a retirar
        """
        if  not self.has_account:
            raise NoAccountException()

        if amount <=self.balance:
            self.balance -= amount
        else: 
            raise InsufficientFunds()
    
    def deposit_amount(self,amount):
        """
            Método para depositar dinero de la cuenta. Si el usuario no tiene cuenta, lanza una excepción.

            Args:
            amount(float):Monto a depositar
        
        """
        if not self.has_account:
            raise NoAccountException()
        if amount >0:
            self.balance += amount
        else: 
            print('La cantidad no puede ser negativa')
        
    def get_balance(self):
        """
           Método para consultar el balance de la cuenta. Si el usuario no tiene cuenta, lanza una excceptión. 
        """
        if not self.has_account:
            raise NoAccountException()
        return self.balance

    def transfer_amount(self,amount,sender):
        """ 
            Método para transferir dinero desde un remitente al usuario
            Se comprueba si el  remitente existe, es un objeto de la clase BankUser, tiene cuenta, y tiene 
            suficientes fondos. Se comprueba igualemente si el usuario tiene cuenta

            Args: 
            amount (float): Monto a transferir
            sender (BankUser): Objeto de la clase BankUser que realiza la transferencia.
    
        """

        if not isinstance(sender,BankUser) or not sender :
            raise NonExistentUser('El usuario remitente no exite')

        if not self.has_account:
            raise NoAccountException('El usuario receptor no tieen cuenta')
        
        if not sender.has_account:
            raise NoAccountException('El usuario remitente  no tiene cuenta')
    
        if amount > sender.get_balance():
            raise InsufficientFunds('El usuario remitente no tiene fondos suficientes')
        
        self.deposit_amount(amount)
        sender.withdraw_amount(amount)
       

