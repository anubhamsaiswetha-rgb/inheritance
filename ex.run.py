class Person:
    def details(self):
        print("person details")
class Employee(Person):
    def details(self):
        print("Employee details")
class Manager(Person):
    def details(self):
        print("Manager details")
p=Person()
e=Employee()
m=Manager()

p.details()
e.details()
m.details()