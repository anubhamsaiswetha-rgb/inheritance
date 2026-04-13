class Animal:
    def greet(self):
        print("Hello street")
class Cat(Animal):
    def speak(self):
        print("I do meowww")
class Dog(Animal):
    def bark(self):
        print("I do bowwboww")
c=Cat()
d=Dog()
c.greet()
c.speak()
d.greet()
d.bark()