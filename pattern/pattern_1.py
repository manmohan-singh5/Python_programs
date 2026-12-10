"""
print("*")
print('*')
print("*")
print('*')
print("*")
print('*')

"""

# how to control the row int the pattern program
'''
Q.1]============================================================================

*
*
*
*
*
'''
"""
row = int(input("row: "))

for i in range(row):
    print("*")
    
"""

'''
Q.2]=========================================================================

* * * *
* * * *
* * * *
* * * *
* * * *
'''
# but this is bad approach west way is using nested loop

"""
row = int(input("row: "))

for i in range(row):
    print("* * * *")
    
"""
# how to control the row and colun into the pattern program

# using nested for loop ####################################
"""
row = int(input("row: "))
col = int(input("col: "))

for i in range(row):
    for j in range(col):
        print("*",end=" ")
    print()
"""
'''
Q.3]    3 X 3 =====================================================================

1 2 3
4 5 6
7 8 9

'''
"""
row = int(input("row: "))
col = int(input("col: "))
val = 1

for i in range(row):
    for j in range(col):
        print(val,end=" ")
        val += 1

    print()
    
"""
# control the value of column by if condition
'''
Q.4]=======================================================================

row: 4
col: 4

1 2 3 4 
5 6 7 8 
9 1 2 3 
4 5 6 7 
'''
"""
row = int(input("row: "))
col = int(input("col: "))
val = 1

for i in range(row):
    for j in range(col):
        print(val,end=" ")
        val += 1

        if val>9:
            val = 1

    print()
"""
'''
Q.5]===================================================================

row: 4
col: 4

9 8 7 6 
5 4 3 2 
1 9 8 7 
6 5 4 3 

'''
"""
row = int(input("row: "))
col = int(input("col: "))
val = 9

for i in range(row):
    for j in range(col):
        print(val,end=" ")
        val -= 1

        if val<1:
            val = 9

    print()
"""
'''
Q.6]===================================================================

row: 4
col: 3

1 1 1 
2 2 2 
3 3 3 
4 4 4 

'''
"""
row = int(input("row: "))
col = int(input("col: "))

for i in range(1,row+1):
    for j in range(col):
        print(i,end=" ")  

    print()
"""
# another approach
"""
row = int(input("row: "))
col = int(input("col: "))
val = 1
for i in range(1,row+1):
    for j in range(col):
        print(val,end=" ")  

    val += 1
    print()
"""
'''
Q.7]===================================================

row: 10
col: 10

1 1 1 1 1 1 1 1 1 1 
2 2 2 2 2 2 2 2 2 2 
3 3 3 3 3 3 3 3 3 3 
4 4 4 4 4 4 4 4 4 4 
5 5 5 5 5 5 5 5 5 5 
6 6 6 6 6 6 6 6 6 6 
7 7 7 7 7 7 7 7 7 7 
8 8 8 8 8 8 8 8 8 8 
9 9 9 9 9 9 9 9 9 9 
1 1 1 1 1 1 1 1 1 1 

'''
"""
row = int(input("row: "))
col = int(input("col: "))
val = 1
for i in range(1,row+1):
    for j in range(col):
        print(val,end=" ")  

    val += 1
    if val>9:
        val = 1
    print()
"""
'''
Q.8]=================================================================

row: 4
col: 3

1 2 3 
1 2 3 
1 2 3 
1 2 3 

'''

"""
row = int(input("row: "))
col = int(input("col: "))

for i in range(1,row+1):
    val = 1
    for j in range(col):
        print(val,end=" ")  
        val += 1
    print()
"""
# another approach control the value
'''
Q.9]==============================================================================

row: 11
col: 12

row: 3
col: 25

1 2 3 4 5 6 7 8 9 1 2 3 
1 2 3 4 5 6 7 8 9 1 2 3 
1 2 3 4 5 6 7 8 9 1 2 3 
1 2 3 4 5 6 7 8 9 1 2 3 
1 2 3 4 5 6 7 8 9 1 2 3 
1 2 3 4 5 6 7 8 9 1 2 3 
1 2 3 4 5 6 7 8 9 1 2 3 
1 2 3 4 5 6 7 8 9 1 2 3 
1 2 3 4 5 6 7 8 9 1 2 3 
1 2 3 4 5 6 7 8 9 1 2 3 
1 2 3 4 5 6 7 8 9 1 2 3 
'''
"""
row = int(input("row: "))
col = int(input("col: "))
val =1 
for i in range(1,row+1):
    
    for j in range(col):
        print(val,end=" ")  
        val += 1

        if val>9:val=1
    print()
    val = 1
"""
'''
Q.10]====================================================================

row: 4
col: 3

4 4 4 
3 3 3 
2 2 2 
1 1 1 
'''
"""
row = int(input("row: "))
col = int(input("col: "))
val = row
for i in range(1,row+1):
    for j in range(col):
        print(val,end=" ")  
    print()
    val -= 1
"""
'''
Q.11]============================================================================

row: 12
col: 13

9 9 9 9 9 9 9 9 9 9 9 9 9 
8 8 8 8 8 8 8 8 8 8 8 8 8 
7 7 7 7 7 7 7 7 7 7 7 7 7 
6 6 6 6 6 6 6 6 6 6 6 6 6 
5 5 5 5 5 5 5 5 5 5 5 5 5 
4 4 4 4 4 4 4 4 4 4 4 4 4 
3 3 3 3 3 3 3 3 3 3 3 3 3 
2 2 2 2 2 2 2 2 2 2 2 2 2 
1 1 1 1 1 1 1 1 1 1 1 1 1 
9 9 9 9 9 9 9 9 9 9 9 9 9 
8 8 8 8 8 8 8 8 8 8 8 8 8 
7 7 7 7 7 7 7 7 7 7 7 7 7

'''
"""
row = int(input("row: "))
col = int(input("col: "))
val = row
if val>9:val = 9

for i in range(row):
    for j in range(col):
        print(val,end=" ")  
    print()
    val -= 1

    if val<1:val = 9
"""    
'''
Q.12]=============================================================

row: 4
col: 3

3 2 1 
3 2 1 
3 2 1 
3 2 1 
'''
"""
row = int(input("row: "))
col = int(input("col: "))
val = col

for i in range(row):
    for j in range(col):
        print(val,end=" ")  
        val -= 1
    print()
    val = col
"""

'''
Q.12]=============================================================

row: 4
col: 3

A B C 
D E F 
G H I 
J K L 
'''
"""
row = int(input("row: "))
col = int(input("col: "))
val = 1

for i in range(row):
    for j in range(col):
        print(chr(64+val),end=" ")
        val += 1

    print()
    
"""
# another approach
"""
row = int(input("row: "))
col = int(input("col: "))
val = 65

for i in range(row):
    for j in range(col):
        print(chr(val),end=" ")
        val += 1

    print()
"""
# another approach and control the value
'''
row: 32
col: 34

'''
"""
row = int(input("row: "))
col = int(input("col: "))
val = ord('A')

for i in range(row):
    for j in range(col):
        print(chr(val),end=" ")
        val += 1

        if val>ord('Z'):
            val = ord('A')

    print()
    
    """