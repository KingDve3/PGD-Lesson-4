
a = ["david", "happy", 5, 3, 25.31, True]
print(a[0])
print(len(a))
a.append("Rock")
print(a)
a.insert(3,"hello")
print(a)
a.pop()
print(a)
a.pop(3)
print(a)
matrix=[[1,2,3],[4,5,6],[7,8,9]]
print(matrix[1][1])
print(matrix[1][2])
print(matrix[2][0])
print("Number of rows :", len(matrix))
print("Number of columns :", len(matrix[0]))
print (matrix)
for i in range(3):
    for j in range(3):
        print(matrix[i][j], end=" ")
    print("\n")
matrixA = [[1, 2],[3,4]]
matrixB = [[5, 6], [8,9]]
result = [[0, 0], [0, 0]]
for i in range(0,2):
    for j in range(0,2):
        result[i][j] = matrixA[i][j] + matrixB[i][j]
for i in range(0,2):
    for j in range(0,2):
        print(result[i],[j], end=" ")
    print("\n")
