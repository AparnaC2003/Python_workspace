def convertion(num,base):
    quot=num
    rem=""
    remainder="0123456789ABCDEF"
    while(quot>0):
        rem=remainder[quot%base]+rem
        quot=quot//base
    return rem

n = int(input("enter the number = "))
b = int(input("enter the base of the resultant u need = "))
reminder = convertion(n,b)
if(b==2):
    print("binary of ",n,' = ',reminder)
elif(b==8):
    print("octadecimal of ",n,' = ',reminder)
elif(b==16):
    print("hexadecimal of ",n,' = ',reminder)
else:
    print("not applicable")




    


