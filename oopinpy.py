class Bikes:
    def __init__(self,name,brande,price):
        self.name=name
        self.brand=brande
        self.price=price

    def __str__(self):
        # return "i love bikes"
        return str(b.brand)

b=Bikes("BMW 4368","BMW","25lakh")
print(b)   #will say that its the object.........it will change when str method is added
print(b.name)


class square:
    def __init__(self,length,breadth):
        self.len=length
        self.bread=breadth

    def area(self):
        Area=self.len*self.bread
        return Area
    
S=square(5,3)
print(S.area())
S.len=10         #updating the value of length
print(S.area())


# empty class formation using pass
class hello:
    pass