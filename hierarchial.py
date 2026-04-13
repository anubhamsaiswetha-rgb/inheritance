class Person:
    def greet(self):
        print("Hello children")
class Student(Person):
    def study(self):
        print("student is studying")
class Employee(Person):
    def work(self):
        print("employee is working")
s=Student()
e=Employee()
s.greet()
s.study()
e.greet()
e.work()   