class bankaccount:
    def greet(self):
        print("balance:6000")
class savings(bankaccount):
    def save(self):
        print("savings are good")
class current(bankaccount):
    def current(self):
        print("premium savings are evaluated")
class premium(savings,current):
    def assign(self):
        print("both includes good savings")
stu=savings()
emp=current()
int=premium()

stu.greet()
stu.save()

emp.greet()
emp.current()

int.greet()
int.save()
int.current()
int.assign()
