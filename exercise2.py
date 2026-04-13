class Person:
    def show_grandparent(self):
        print("name: swetha")
class Employee(Person):
    def show_parent(self):
        print("salary:60000")
class Manager(Employee):
    def show_child(self):
        print("department: IT")
c=Manager()
c.show_grandparent()
c.show_parent()
c.show_child()