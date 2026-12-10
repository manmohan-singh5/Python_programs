'''
Q.1

4 X 5

1 * 2 * 3 
* 4 * 5 *
6 * 7 * 8
* 9 * 1 *

4 X 4

1 * 2 *
3 * 4 * 
5 * 6 *
7 * 8 *

'''
# my method
"""
row = int(input("row: "))
col = int(input("col: "))
val = 1

for i in range(row):
    for j in range(1,col+1):
        if j%2!=0:
            print(val,end=" ")
            val += 1
            
            if val>9:val=1
            

        else:
            print("*",end=" ")
            
    
    print()
""" 

"""
# sir logic

row = int(input("row: "))
col = int(input("col: "))
val = 1
pos = True

for i in range(row):
    for j in range(col):
        if pos:
            print(val,end=" ")
            val += 1

            if val>9:val=1
            pos = False

        else:
            print("*",end=" ")
            pos = True
    
    print()

"""

'''
Q.2

1 * 2 *
1 * 2 * 
1 * 2 *
1 * 2 *

'''
"""
row = int(input("row: "))
col = int(input("col: "))
val = 1
pos = True

for i in range(row):
    for j in range(col):
        if pos:
            print(val,end=" ")
            val += 1

            if val>9:val=1
            pos = False

        else:
            print("*",end=" ")
            pos = True
    
    print()
    val = 1

"""


'''
Q.2

1 1 1 1
* * * *
2 2 2 2
* * * *

'''
"""
row = int(input("row: "))
col = int(input("col: "))
val = 1
for i in range(1,row+1):
    for j in range(1,col+1):
        if i%2!=0:
            print(val,end=" ")
        else:
            print("*",end=" ") 
            if val>=9:val=0
    print()
    if i%2==0:
        val += 1
        
"""