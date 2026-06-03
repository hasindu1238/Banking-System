class Customer:
    def __init__(self, customer_id, name, email):
        self.customer_id = customer_id
        self.name = name
        self.email = email
class Account:
    def __init__(self, account_number, balance=0):
        self.account_number = account_number
        self.__balance = balance

    def get_balance(self):
        return self.__balance
    
    def deposit(self, amount):
        if( amount > 0):
            self.__balance += amount
            return f"Deposited {amount}. New balance : {self.__balance}"
        else:
            return "Deposited amount must be positive"
        
    def withdraw(self, amount):
        if(amount > self.__balance):
            return "Insufficient balance."
        else:
            self.__balance -= amount
            return f"Withdraw {amount}. Remaining balance: {self.__balance}"
        
class Bank:
    def __init__(self, name):
        self.name = name
        self.customers = {}
        self.accounts = {}

    def add_cumtomer(self, customer_id, name, email):
        new_customer = Customer(customer_id, name, email)
        self.customers[customer_id] = new_customer
        return f"Customer {name} added successfully"
    
    def open_account(self, customer_id, account_number):
        if customer_id in self.customers:
            new_account = Account(account_number)
            self.accounts[account_number] = new_account
            return f"Account {account_number} opened for customer {self.customers[customer_id].name}"
        else:
            return "Customer Not found"
        
    def deposit_to_account(self, account_number, amount):
        if account_number in self.accounts:
            return self.accounts[account_number].deposit(amount)
        else:
            return f"Account not found"
        
    def withdraw_from_account(self, account_number, amount):
        if account_number in self.accounts:
            return self.accounts[account_number].withdraw(amount)
        else:
            return f"Account not found"
        
    def display_customers(self):
        print("Bank Customer: ")
        for customer_id, customer in self.customers.items():
            print(f"ID: {customer_id}, Name: {customer.name}, Email: {customer.email}.")


my_bank = Bank("ABC Bank")

print(my_bank.add_cumtomer(1,"Hasindu Lakshith", "hasindu123@gmail.com"))

print(my_bank.add_cumtomer(2,"Kavindu", "kavindu@gmail.com"))

print(my_bank.open_account(1,100))

print(my_bank.deposit_to_account(100, 2000))
print(my_bank.withdraw_from_account(100, 500))

my_bank.display_customers()