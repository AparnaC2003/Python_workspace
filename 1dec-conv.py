def convertion(num,base):
    quot=num
    rem=[]
    while(quot>0):
        rem.append(quot%base)
        quot=quot//base
    return rem

n = int(input("enter the number = "))
b = int(input("enter the base of the resultant u need = "))
reminder = convertion(n,b)
if(b==2):
    print("binary of ",n,' = ',reminder[::-1])
elif(b==8):
    print("octadecimal of ",n,' = ',reminder[::-1])
elif(b==16):
    print("hexadecimal of ",n,' = ',reminder[::-1])
else:
    print("not applicable")




    


