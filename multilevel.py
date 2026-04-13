class Grandparent:
    def greet_grandparent(self):
        print("Hello from Grandparent")
class Parent(Grandparent):
    def greet_parent(self):
        print("Hello from parent")
class Child(Parent):
    def greet_child(self):
        print("Hello from child")
c=Child()
c.greet_grandparent()
c.greet_parent()
c.greet_child()