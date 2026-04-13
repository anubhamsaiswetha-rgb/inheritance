class Technical:
    def coding (self):
        print("skill: coding in python")

class NonTechnical:
    def management(self):
        print("skill: project Management")

class Employee(Technical, NonTechnical):
    def __init__(self, name):
        self.name=name
    def show_name(self):
        print(f"employee name:{self.name}")
emp=Employee("swetha")
emp.show_name()
emp.coding()
emp.management()
