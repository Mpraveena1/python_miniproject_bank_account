class Account:
    def __init__(self, account_no, name, balance=0):
        self.__account_no = account_no  
        self.name = name
        self.__balance = balance        

    def deposit(self, amount):
        self.__balance += amount
        print("deposit", amount, "balance:", self.__balance)

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            print("withdraw", amount, "balance:", self.__balance)
        else:
            print("not enough balance")

    def get_account_no(self):    
        return self.__account_no

    def get_balance(self):
        return self.__balance   


class Saving_Account(Account):
    def interest(self):
        interest = self.get_balance() * 0.05

        self.deposit(interest)  

    def display_balance(self):
        print("account_no:", self.get_account_no())
        print("name:", self.name)
        print("balance:", self.get_balance())


class Current_Account(Account):
    def __init__(self, account_no, name, balance=0, over_limit=50000):
        super().__init__(account_no, name, balance)
        self.over_limit = over_limit

    def withdraw(self, amount):
        if amount <= self.get_balance() + self.over_limit:
            
            self._Account__balance -= amount  
            print("withdraw", amount, "balance", self.get_balance())
        else:
            print("overlimit exceeded")



ob = Saving_Account(12340, "arjun", 1000)
ob.deposit(500)
ob.interest()
ob.withdraw(200)
ob.display_balance()
print()

ob1 = Current_Account(56789, "praveena", 2000)
ob1.deposit(6000)
ob1.withdraw(60000)