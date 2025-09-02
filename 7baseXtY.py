# binary/hex/oct to decimal
def To_dec(n,from_base):
    n=str(n)
    length=len(n)
    dec=0
    while(length>0):
        for i in n:
            dec+=int(i)*from_base**(length-1)
            length-=1
    return dec

# decimal to binary,oct,hex
def convertion(num,to_base):
    quot=num
    rem=""
    remainder="0123456789ABCDEF"
    while(quot>0):
        rem=remainder[quot%to_base]+rem
        quot=quot//to_base
    return rem

number=int(input("enter the number = "))
Base=int(input("enter the base of number = "))
newBase = int(input("enter the newbase =  "))
flag=1

# main
while(flag==1):
    if((Base==2 or Base==8 or Base==16) and newBase==10):
        result=To_dec(number,Base)
        print("decimal of number = ",result)
    elif(Base==10 and (newBase==2 or newBase==8 or newBase==16)):
        result=convertion(number,newBase)
        print(result)
    elif((Base==16 or Base==8 ) and (newBase==8 or newBase==16)):
        result=To_dec(number,Base)
        print(convertion(result,newBase))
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
