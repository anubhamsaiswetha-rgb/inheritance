class Person:
    def greet(self):
        print("Hi from person")
class Student(Person):
    def study(self):
        print("student is studying")
class Employee(Person):
    def work(self):
        print("employee is working")
class Intern(Student,Employee):
    def assign(self):
        print("intern is doing the assignments")
stu=Student()
emp=Employee()
int=Intern()

stu.greet()
stu.study()

emp.greet()
emp.work()

int.greet()
int.study()
int.work()
int.assign()
