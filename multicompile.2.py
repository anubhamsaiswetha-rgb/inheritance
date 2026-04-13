class item:
    def __init__(self, price):
        self.price=price
    def __mul__(self, other):
        return self.price*other.price
    
i1=item(5)
i2=item(10)
print("total cost:",i1*i2)