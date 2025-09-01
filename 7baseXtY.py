# binary to decimal
def Bin_dec(n):
    n=str(n)
    length=len(n)
    dec=0
    while(length>0):
        for i in n:
            dec+=int(i)*2**(length-1)
            length-=1
    return dec

# decimal to hexadecimal,binary,oct
def convertion(num,base):
    quot=num
    rem=[]
    while(quot>0):
        rem.append(quot%base)
        quot=quot//base
    return rem[::-1]

number=int(input("enter the number = "))
Base=int(input("enter the base of number = "))
newBase = int(input("enter the newbase =  "))
flag=1

# bin to dec
while(flag==1):
    if(Base==2 and newBase==10):
        result=Bin_dec(number)
        print("decimal of number = ",result)
    elif(Base==10 and (newBase==2 or newBase==8 or newBase==16)):
        result=convertion(number,newBase)
        print(result)
    else:
        print("not applicable")

    print("do u want to continue??yes/no")
    goon=input()
    if(goon=="yes"):
        flag==1
        number=int(input("enter the number = "))
        Base=int(input("enter the base of number = "))
        newBase = int(input("enter the newbase =  "))
    else:
        flag==0
        break
