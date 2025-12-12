class BankAccount:
    def __init__ (self, account_number):
        """Initialize a bank account"""
        self.account_number = account_number
        self.balance = 0 
    
    def deposit(self, amount):
        """Deposit money into the account"""
        if amount <= 0:
            print("Error: Deposit amount must be positive!")
            return False
        
        self.balance += amount
        print(f"Deposited ${amount:.2f}. New balance: ${self.balance: .2f}")
        return True
    
    def withdraw(self, amount):
        """"Withdraw money from the account """
        if amount <= 0:
            print("Error: Withdrawl amount must be positive! ")
            return False
        
        #check if there's enough money
        if amount > self.balance:
            print(f"Error: Insufficient funds! Your balance is ${self.balance:.2f}")
            return False
        
        self.balance -= amount
        print(f"Withdrew ${amount:.2f}. New balance: ${self.balance:.2f}")

    def check_balance(self):
        """Check and display balance """
        print(f"Account {self.account_number} - Current balance ${self.balance:.2f}")
        return self.balance
    
    def transfer(self, other_account, amount):
        """Transfer money to another account """
        if amount <= 0:
            print("Error: Transfer amount must be positive!")
            return False
        #check if theres enough money to transfer
        if amount > self.balance:
            print(f"Error: Insufficient funds for transfer! Your balance is ${self.balance:.2f}")
            return False
        
        #perform the transfer
        self.balance -= amount
        other_account.balance += amount

        print(f"\nTransfer successful!")
        print(f"Transferred ${amount:.2f} from Account {self.account_number} to Account {other_account.account_number}")
        print(f"Account {self.account_number} new balance: ${self.balance:.2f}")
        print(f"Account {other_account.account_number} new balance ${other_account.balance:.2f}")
        return True
    
print("=== Bank Account System Demo ===\n")

#create accounts
account1 = BankAccount("ACC001")
account2 = BankAccount("ACC002")

print("--- Initial Account information --- ")
account1.check_balance()
account2.check_balance()

print("\n---Depositiing Money ----")
account1.deposit(1000)
account2.deposit(500)

print("\n --- Withdrawing Money ---")
account1.withdraw(200)

print("\n --- Checking Balances ---")
account1.check_balance()
account2.check_balance()

print("\n--- Testing Error Handling ---")
account1.withdraw(-50)
account2.withdraw(1000)
account1.deposit(-100)

print("\n --- Transferring Money ---")
account1.transfer(account2, 300)

print("\n--- Final Balances --- ")
account1.check_balance()
account2.check_balance()

print("\n --- Testing Invalid Transfer ---")
account2.transfer(account1, 10000)
