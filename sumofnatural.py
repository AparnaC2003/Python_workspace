# sum of n natural numbers
def nsum(n):
    if n==1:
        return 1
    else:
        return n+nsum(n-1)
print(nsum(5))
