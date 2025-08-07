from BankUser import BankUser
from exceptions import NonExistentUser,NoAccountException,InsufficientFunds

#Caso de uso:
#a. Crear dos usuarios: "Alicia" con saldo inicial de 100 y "Bob" con saldo inicial de 50, ambos con cuenta corriente.
user_alicia= BankUser('Alicia',100,True)
user_bob=  BankUser('Bob',50,True)

# b. Agregar 20 unidades al saldo de Bob.
#c. Transferir 80 unidades de Bob a Alicia.
#d. Retirar 50 unidades del saldo de Alicia.

try:
    #b
    user_bob.deposit_amount(20)
    print(f'Saldo actual de {user_bob.name}: {user_bob.get_balance()}')
    
    #c
    #Esto genera una exception InsufficientFunds  porque Bob solo tiene 70 
    #El saldo inicial es de 50, se deposita 20 y se intenta transferir 80
    
    user_alicia.transfer_amount(80,user_bob)
    print(f'Saldo actual de {user_bob.name}: {user_bob.get_balance()}')
    print(f'Saldo actual de {user_alicia.name}: {user_alicia.get_balance()}')

    #d
    user_alicia.withdraw_amount(50)
    print(f'Saldo actual de {user_alicia.name}: {user_alicia.get_balance()}')


except NoAccountException as e:
    print(f"Error: {e}")
except InsufficientFunds as e:
    print(f"Error: {e}")
except NonExistentUser as e:
    print(f"Error: {e}")
except Exception as e:
    print(f"Error inesperado: {e}")