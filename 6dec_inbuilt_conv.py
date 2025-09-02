# decimal to binary,oct,hex
def convertion(num,base):
    quot=num
    rem=""
    remainder="0123456789ABCDEF"
    while(quot>0):
        rem=remainder[quot%base]+rem
        quot=quot//base
    return rem

x=int(input("enter the number : "))
to_base = int(input("enter the to_base : "))
print(convertion(x,to_base))


# inbuilt functions for conversion
number = int(input("enter the number : "))
print("Binary:", bin(number))
print("Octal:", oct(number))
print("Hexadecimal:", hex(number))