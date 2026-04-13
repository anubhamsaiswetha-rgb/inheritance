class Bankaccount:
    def __init__(self, accno, balance):
        self.accno=accno
        self.balance=balance

    def show_info(self):
        print(f"accno: {self.accno}, balance: {self.balance}")
class savings(Bankaccount):
    def __init__(self,accno,balance,interestrate):
        super().__init__(accno,balance)
        self.interestrate=interestrate
    def show_savingsaccount_info(self):
        print(f"accno: {self.accno}, balance: {self.balance}, interestrate: {self.interestrate}")
person=savings(123456789012,2000, 2)
person.show_info()
person.show_savingsaccount_info()