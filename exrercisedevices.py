class Device:
    def greet(self):
        print("switched on")
class laptop(Device):
    def show(self):
        print("laptop: coding")

class mobile(Device):
    def show(self):
        print("mobile: call")
l=laptop()
m=mobile()
l.greet()
l.show()
m.greet()
m.show()
        