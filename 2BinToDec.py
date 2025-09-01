n=input("enter the binary number = ")
length=len(n)
dec=0
while(length>0):
    for i in n:
        dec+=int(i)*2**(length-1)
        length-=1
    print("decimal of ",n,' = ',dec)

