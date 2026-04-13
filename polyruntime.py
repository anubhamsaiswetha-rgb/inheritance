class Vehicle:
    def start(self):
        print("Vehicle is starting")
class Tractor(Vehicle):
    def start(self):
        print("Tractor engine started")
v=Vehicle()
t=Tractor()
v.start()
t.start()