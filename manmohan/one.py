'''
Q.1]===================================================================================

4 X 4

A A A A
B B B B
C C C C
D D D D
'''
# using for loop
"""
row = int(input("row: "))
col = int(input("col: "))

for i in range(row):
    for j in range(col):
        print(chr(65+i),end=" ")
    print()

"""
# using singlr for loop
"""
row = int(input("row: "))
col = int(input("col: "))

val = 1

for i in range(row):
    print(chr(64+val)*col ,end="\n")
    val += 1
"""
# using for loop another approach
"""
row = int(input("row: "))
col = int(input("col: "))
val = 1
for i in range(row):
    for j in range(col):
        print(chr(64+val),end=" ")

    print()
    val += 1
"""
# using while loop
"""
row = int(input("row: "))
col = int(input("col: "))

i = 1
while i<=row:
    j = 1
    while j<=col:
        print(chr(64+i),end=" ")
        j += 1

    print()
    i += 1

"""
# using while loop another approach
"""
row = int(input("row: "))
col = int(input("col: "))
val = 1
i = 1
while i<=row:
    j = 1
    while j<=col:
        print(chr(64+val),end=" ")
        j += 1
    val += 1
    print()
    i += 1

"""


'''
Q.2]===================================================================================

4 X 4

A B C D
A B C D
A B C D
A B C D

'''
# using for loop
"""
row = int(input("row: "))
col = int(input("col: "))
val = 1
for i in range(row):
    for j in range(col):
        print(chr(64+val),end=" ")
        val += 1

    print()
    val = 1
"""    
# using while loop
"""
row = int(input("row: "))
col = int(input("col: "))

i = 1
while i<=row:
    j = 1
    while j<=col:
        print(chr(64+j),end=" ")
        j += 1

    print()
    i += 1
"""
'''
Q.3]==================================================================================

4 X 4

D D D D
C C C C
B B B B
A A A A

'''
# using while loop
"""
row = int(input("row: "))
col = int(input("col: "))

i = row
while i>=1:
    j = 1
    while j<=col:
        print(chr(64+i),end=" ")
        j += 1

    print()
    i -= 1
"""
# using for loop
"""
row = int(input("row: "))
col = int(input("col: "))
val = 4
for i in range(row):
    for j in range(col):
        print(chr(64+val),end=" ")

    print()
    val -= 1
"""

'''
Q.4]===================================================================================

4 X 4

D C B A
D C B A
D C B A
D C B A
'''

# using for loop
"""
 
"""
# using while loop
"""
row = int(input("row: "))
col = int(input("col: "))

i = 1
while i<=row:
    j = col
    while j>=1:
        print(chr(64+j),end=" ")
        j -= 1

    print()
    i += 1
"""




