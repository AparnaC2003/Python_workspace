from decimal import Decimal,getcontext
n=int(input("enter the no. of terms : "))
getcontext().prec = 50 # Set precision to 50 decimal places
pi=0
for i in range(n):
    pi+=Decimal(((-1)**i))/Decimal((2*i+1))
print(pi*4)