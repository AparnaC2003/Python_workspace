# numeric datatype
x=23
y=3.4
z=3+4j

print(x,type(x))
print(y,type(y))
print(z,type(z))    
print(x,y,z)

# stringdatatype
s="hello"
print(s,type(s))

# multiline string - can use triple single or double quotes
names="""alice
sara
thanya"""
print(names,type(names))

# boolean datatype
b=True  
print(b,type(b))

# value assigning
a,b,c=1,2,3
print(a,b,c)

# unpacking in list - here the no. of elements in list and the no. of variables should be the same
l=[4,5,6]
u,v,w=l
print(u,v,w)

# type conversion
l=5
m=2.4
n=3j
o=float(l)  # converting int to float
print(o,type(o))
p=int(m)  # converting float to int
print(p,type(p))
q=complex(l)  # converting int to complex
print(q,type(q))    

# cannot convert a complex no. in to any type