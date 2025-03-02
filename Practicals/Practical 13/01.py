def addMatrices(mat1,mat2):
    return [[mat1[i][j]+mat2[i][j] for j in range (len(mat1[0]))] for i in range (len(mat1))]
def subMatrices(mat1,mat2):
    return [[mat1[i][j]-mat2[i][j] for j in range(len(mat1[0]))] for i  in range (len(mat1))]
def mulMatrices(mat1,mat2):
    return [[mat1[i][j]*mat2[i][j] for j in range (len(mat1[0]))] for i in range (len(mat1))]
def divMatrices(mat1,mat2):
    return [[mat1[i][j]/mat2[i][j] for j in range(len(mat1[0]))] for i  in range (len(mat1))]

mat1 = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
mat2 = [[9, 8, 7], [6, 5, 4], [3, 2, 1]]

print("Matrix Addition : ")
print(addMatrices(mat1,mat2))

print("Matrix Substraction : ")
print(subMatrices(mat1,mat2))

print("Matrix Multiplication : ")
print(mulMatrices(mat1,mat2))

print("Matrix Division : ")
print(divMatrices(mat1,mat2))