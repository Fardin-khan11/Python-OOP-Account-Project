class account:
    def __init__(self, account_no, balance):
        self.account_no = account_no
        self.balance = balance

    def credit(self, amount):
        self.balance = self.balance + amount
        return self.balance

    def debit(self, amount):
        if amount < self.balance:
            self.balance = self.balance - amount
            return self.balance

    def show_balance(self,):
        return self.balance


account_no = "Enetr your account.no :"
balance = 1000
customer = account(account_no, balance)
work = input("What you want to do\n1.credit amount\n2.debit account\n3.show balance\n")
if work == "1":
    credits = int(input("Enter amount :"))
    print(" this is your balance after credit:", customer.credit(credits))
elif work == "2":
    debit = int(input("Enetr withdraw amount:"))
    print(" this is your balance after debit:", customer.debit(debit))
elif work == "3":
    print(" this is your balance :", customer.show_balance())
else:
    print("invalid")
