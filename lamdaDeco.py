# LAMBDA can have any no. of arguments but only a single expression
x=lambda a,b:a+b+5
print(x(3,6))

u= lambda x,y,z:(x+y)*z
print(u(5,4,10))

#DECORATOR
def changecase(func):
    def innerfunc():
        return func().upper()
    return innerfunc   #here the display is replaced by the innerfunc(function replaced by another function)

@changecase
def display():
    return "welcome"

print(display())

# OR
def changecase(func):
    def innerfunc():
        return func().upper()
    return innerfunc()   #If this returns the funcion, immmediate execution and result will ne string.display has changed to a string not a function(function replaced by string)

@changecase
def display():
    return "welcome"

print(display)

#with aruments

def changecase(func):
    def innerfunc(*args):
        return func(*args).upper()
    return innerfunc   #here the display is replaced by the innerfunc

@changecase
def display(name):
    return f"welcome {name}"

print(display("appu"))