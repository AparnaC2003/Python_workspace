# duplicates allowed
# Heterogeneous datatypes allowed
# changable add,dlt,update...
# ordered(fixed position as entered)

garage = ['car','bus','bike','auto',7,4.5,3+5j,7]
print(garage)

# list constructor
mylist=list(('appu','gopi',3,3.4))
print(mylist)


flowers = ["lilly","rose","jasmin","hibiscus","marrygold","dahlia","sunflower"]
    #       0       1       2           3          4          5        6           positive indexing
    #       -7      -6      -5          -4          -3         -2       -1          negative indexing

print(flowers)
print(len(flowers))

# range of the list(indexing)
print(flowers[1]) 

# list[start : end : step ]
#In slicing, if your start index is after your stop index (in a forward direction) and you don’t specify a negative step, Python will return an empty list [].

print(flowers[1]) 
print(flowers[-1])
print(flowers[-1:])  #last element printed
print(flowers[::1]) #all element of list

print(flowers[3:7])  #start from index 3 till 6th(7-1) index elements
print(flowers[3:7:2]) #step of 2

print(flowers[2:-3]) #from index 2 to -4 index elements(-3 element not printed) 

print(flowers[-3:1:])   #empty list - stsrt comes after stop and not neg step so empty
print(flowers[-3:1:-1])

print(flowers[::-1]) #reverse
print(flowers[:-1:]) #0 index to -2 dahlia .sunflower is not included
print(flowers[-1::])  #sunflower only...becoz no other element infront of it
print(flowers[-1::-1])  #reverse



# changimn the elements in the list

flowers[1]="lotus"
print(flowers)

flowers[2:4]=["waterlilly","Rose"]
print(flowers)