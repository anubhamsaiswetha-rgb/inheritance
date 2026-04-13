
class duck:
    def sound(self):
        print("I do quackquack")
class Dog:
    def sound(self):
        print("I do bowwboww")
def make_sound(obj):
    obj.sound()

c=duck()
d=Dog()

make_sound(d)
make_sound(c)