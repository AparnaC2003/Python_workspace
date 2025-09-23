class Vehicles:
    def __init__(self,name,price):
        self.name=name
        self.price=price
    def display(self):
        print(self.name+self.price)

class cars(Vehicles):   #cars is the child class of the parent vehicles
    #pass
    def __init__(self,name,price):
        # self.name=name
        # self.price=price
        pass

#another method
class car1(Vehicles):
    def __init__(self, name, price):
        Vehicles.__init__(self,name, price)

class car2(Vehicles):
    def __init__(self, name, price):
        super().__init__(name, price)

c1=car2("nano","1lakh")  
c1.display()



class Bikes(Vehicles):
    def __init__(self, name, price,buyer):
        super().__init__(name, price)
        self.buyer=buyer
    
    def buyerdetails(self):
        print("name : ",self.name)
        print("price : ",self.price)
        print("buyer : ",self.buyer)

b1=Bikes("duke","4 lakh","Arun")
b1.buyerdetails()
b1.display()
    