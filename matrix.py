'''
matrix1=[[1,2,3],[4,5,6],[7,8,9]]
for i in matrix1:
    print(i)

print(len(matrix1))
'''

A = [[2,1,4],[1,3,4]]
B = [[6,3,5],[2,5,5]]

resultadd = [[0,0,0],[0,0,0]]

# matrix addition

print("matrix addition")
for i in range(len(A)):                    #gets the no. of rows
    for j in range(len(A[0])):              #gets the no. of columns
        resultadd[i][j] = A[i][j] + B[i][j]

for r in resultadd:
    print(r)

# matrix subtraction

print("matrix subtraction")
resultsub = [[0,0,0],[0,0,0]]

for i in range(len(A)):
    for j in range(len(A[0])):
        resultsub[i][j] = B[i][j] - A[i][j]

for r in resultsub:
    print(r)


# matrix multiplication
# print("matrix multiplication")

# numpy addition
print("numpy addition")
import numpy as np

A = np.array([[2,1],[1,3]])

B = np.array([[6,3],[2,5]])

result = A + B
print(result)

print("numpy multiplication")
multresult = np.dot(A,B)
print(multresult)