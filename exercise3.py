class Vehicle:
    def show_grandparent(self):
        print("Brand: TATA")
class Car(Vehicle):
    def show_parent(self):
        print("Model: LXI")
class SportsCar(Car):
    def show_child(self):
        print("speed: 200kmph")
c=SportsCar()
c.show_grandparent()
c.show_parent()
c.show_child()