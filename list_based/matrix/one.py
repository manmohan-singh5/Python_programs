# 1]. Create a matrix and also addition of two matrix.
"""
row = int(input("Enter the row: "))
col = int(input("Enter the coloum: "))

matrix1 = [[int(input()) for j in range(col)] for i in range(row)]

print("Matrix1")
for i in range(row):
    for j in range(col):
        print(matrix1[i][j],end=" ")
    print()

matrix2 = [[int(input()) for j in range(col)] for i in range(row)]

print("Matrix2")
for i in range(row):
    for j in range(col):
        print(matrix2[i][j],end=" ")
    print()


# res = [[for 0 in range(row)] ]
# matrix addition

for i in range(row):
    for j in range(col):
        res[i][j] = matrix1[i][j] + matrix2[i][j]

print()
print("Result")
for i in range(row):
    for j in range(col):
        print(result[i][j],end=" ")
    print()
    
    
"""

# 2]. max element in the given matrix.
"""
m1 = [
    [1, 3, 4, 1],
    [23, 4, 67, 10],
    [3, 6, 22, 4],
    [11, 22 , 33 ,44]
]

# using single for loop

max_ele = 0

for i in m1:
        if max(i) > max_ele:
            max_ele = max(i)
print(max_ele)

"""
# same program another approach ( but this logic work for all type of matrix which is row and column not equal )
"""
m1 = [
    [1, 3, 4, 1],
    [23, 4, 10],
    [3, 6, 22, 4],
    [11, 22 , 33 , 44, 55, 100]
]

max1 = m1[0][0]

for i in range(len(m1)):
    for j in range(len(m1[i])):
        if m1[i][j] > max1:
            max1 = m1[i][j]
print(max1)

"""
# 3]. sum of each row elements.
"""
m1 = [
    [1, 3, 4, 1],
    [23, 4, 67, 10],
    [3, 6, 22, 4],
    [11, 22 , 33 ,44]
]
sum = 0

for i in range(len(m1)):
    for j in range(len(m1[i])):
        sum = sum + m1[i][j]
    print(f"sum of row-{i+1} ==>",sum)
    sum = 0
    
"""

# 3]. sum of respective colomn elements which means I want to enter the column name.
"""
m1 = [
    [1, 3, 4, 1],
    [23, 4, 67, 10],
    [3, 6, 22, 4],
    [11, 22 , 33 ,44]
]

sum = 0
col = int(input("Enter the column: "))
if col<= 0 or col > len(m1):
    print("Enter proper column number...")
else:
    for i in range(len(m1)):
        sum = sum + m1[i][col-1]
print(f"sum of col-{col}==>",sum)

"""

# 4]. two matrix multiplication


"""
for i in range(len(matrix1)):
    for j in range(len(matrix2[0])):
        for k in range(len(matrix2)):
            result[i][j] += matrix1[i][k] * matrix2[k][j]


# i = 0
# j = 0
#  k = 0, 1, 2

# j = 1

print()
print("Result: ")
for i in range(row):
    for j in range(col):
        print("Result: ",result[i][j])

"""

# find the sum of primery and secondry diagonal and print its difference.
"""
m1 = [
    [1, 7, 8],
    [3, 5, 7],
    [9, 3, 2]
]

p_sum = 0
s_sum = 0

# sum of primaryry diagonal
for i in range(len(m1)):
    for j in range(len(m1)):
        if i==j:
            p_sum = p_sum + m1[i][j]
        # sum of secondry diagonal
        if (i+j)==len(m1)-1:
            s_sum = s_sum + m1[i][j]

"""
"""
# sum of secondry diagonal
for i in range(len(m1)):
    for j in range(len(m1)):
        if (i+j)==len(m1)-1:
            s_sum = s_sum + m1[i][j]
        """
"""
print(m1)
print("Sum of primary diagonal: ",p_sum)
print("Sum of secondary diagonal: ",s_sum)
print("Both diagonal difference is: ",p_sum-s_sum)

"""
# check the given matrix is a identity matrix or not.
"""
m1 = [
    [1, 0, 0],
    [0, 1, 0],
    [0, 0, 1]
]

flag = True   

# sum of primaryry diagonal
for i in range(len(m1)):
    for j in range(len(m1)):
        if i==j and m1[i][j] != 1:
            flag = False
        elif i != j and m1[i][j] != 0:
            flag = False

print(m1)

if flag:
    print("Matrix is identity matrix...")
else:
    print("Matrix is not identity matrix...")

"""
# WAP to transport to the given matrix.
"""
m1 = [
    [1, 2, 3],
    [4, 5, 6]
]

row = len(m1[0])
col = len(m1)

for i in range(row):
    for j in range(col):
        # print((i,j),end=" ")
        print(m1[j][i],end=" ")
    print()
    
"""

# Check the given matrix is a symmetric matrix or not.

"""
m1 = [
    [1, 2],
    [2, 1]
]

m2 = [
    [0, 0],
    [0, 0]
]
row = len(m1[0])
col = len(m1)

for i in range(row):
    for j in range(col):
        # print((i,j),end=" ")
        print(m1[j][i],end=" ")
        m2[i][j] = m1[j][i]
    print()

print("m2: ",m2)

if m1 == m2:
    print("Matrix is Symmetric...")
else:
    print("Matrix is not Symmetric...")

"""

# same program another way.

m1 = [
    [1, 2],
    [2, 1]
]

flag = True

for i in range(len(m1)):
    for j in range(len(m1)):
        if m1[i][j] != m1[j][i]:
            flag = False

if flag:
    print("Matrix is Symmetric...")
else:
    print("Matrix is not Symmetric...")

# WAP to rotate the given matrix to 90 degree for right and left side.












