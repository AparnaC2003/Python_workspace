a=0
b=1
n=int(input("enter the no."))
sum=0
while(n>0):
    if(n==1):
       print(a)
    elif(n==2):
        print(a,b)
    else:
        print(a,b,end=" ")
        for i in range(2,n):
            sum = a+b
            a=b
            b=sum
            print(sum,end=" ")
