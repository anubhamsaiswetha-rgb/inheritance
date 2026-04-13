class Person:
    def __init__(self, name, age):
        self.name=name
        self.age=age

    def show_info(self):
        print(f"name: {self.name}, Age: {self.age}")
class Employee(Person):
    def __init__(self,name,age,salary):
        super().__init__(name,age)
        self.salary=salary
    def show_employee_info(self):
        print(f"name: {self.name}, Age: {self.age}, salary: {self.salary}")
emp=Employee("swetha",20, 46000)
emp.show_info()
emp.show_employee_info()