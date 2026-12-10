'''
Q.1]==========================================

4 X 4


A * B *
A * B *
A * B *
A * B *

'''
"""
row = int(input("row: "))
col = int(input("col: "))
val = 1
pos = True

for i in range(row):
    for j in range(col):
        if pos:
            print(chr(64+val),end=" ")
            val += 1

            if val>26:val=1
            pos = False

        else:
            print("*",end=" ")
            pos = True
    
    print()
    val = 1
"""
    
'''
Q.2]======================================

4 X 4


A A A A
* * * *
B B B B
* * * *

'''
"""
row = int(input("row: "))
col = int(input("col: "))
val = 1

for i in range(1,row+1):
    for j in range(1,col+1):
        if i%2!=0:
            print(chr(64+val),end=" ")
        else:
            print("*",end=" ")
            if val>=26:val=0
    
    print()
    if i%2==0:
        val += 1

"""


'''
Q.3]======================================

4 X 4


Z Z Z Z
* * * *
Y Y Y Y
* * * *

'''
"""
row = int(input("row: "))
col = int(input("col: "))
val = 26

for i in range(1,row+1):
    for j in range(1,col+1):
        if i%2!=0:
            print(chr(64+val),end=" ")
        else:
            print("*",end=" ")
            if val<=1:val=27
    
    print()
    if i%2==0:
        val -= 1
"""
'''
Q.4]======================================

4 X 4


Z * Y *
Z * Y *
Z * Y *
Z * Y *

'''
"""
row = int(input("row: "))
col = int(input("col: "))
val = 25
pos = True

for i in range(row):
    for j in range(col):
        if pos:
            print(chr(65+val),end=" ")
            val -= 1

            if val<0:val=25
            pos = False

        else:
            print("*",end=" ")
            pos = True
    
    print()
    val = 25

"""
# print(chr(90)) # Z
'''
Q.5]======================================

4 X 4


2 * 1 *
2 * 1 *
2 * 1 *
2 * 1 *

'''
"""
row = int(input("row: "))
col = int(input("col: "))
val = 2
pos = True

for i in range(row):
    for j in range(col):
        if pos:
            print(val,end=" ")
            val -= 1

            if val<=0:val=9
            pos = False

        else:
            print("*",end=" ")
            pos = True
    
    print()
    val = 2
"""

'''
Q.6]======================================

4 X 4


2 2 2 2
* * * *
1 1 1 1
* * * *

'''
"""
row = int(input("row: "))
col = int(input("col: "))
val = 2

for i in range(1,row+1):
    for j in range(1,col+1):
        if i%2!=0:
            print(val,end=" ")
        else:
            print("*",end=" ")
            if val<=1:val=10
    
    print()
    if i%2==0:
        val -= 1
"""

'''
Q.7]======================================

4 X 5

A * B * C
* D * E *
F * G * H
* I * J *

'''
"""
row = int(input("row: "))
col = int(input("col: "))
val = 1
pos = True

for i in range(1,row+1):
    for j in range(1,col+1):
        if  pos: #j%2!=0:
            print(chr(64+val),end=" ")
            val += 1
            pos = False
        else:
            print("*",end=" ")
            #if val>=27:val=1
            pos = True
       
    print()
"""
# sir logic
"""
row = int(input("row: "))
col = int(input("col: "))
val = 1
pos = True

for i in range(row):
    for j in range(col):
        if pos:
            print(chr(64+val),end=" ")
            val += 1

            if val>26:val=1
            pos = False

        else:
            print("*",end=" ")
            pos = True
    
    print()

"""
    