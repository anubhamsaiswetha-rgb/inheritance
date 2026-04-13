class Person:
    def __init__(self,first_name,last_name):
        self.first_name=first_name
        self.last_name=last_name

    def __add__(self,other):
        return self.first_name+ " " + other.last_name
p1=Person("sai swetha", "A")
p2=Person("Anubham", "MalliKarjuna")
print("Full name: ",p1 +p2)
