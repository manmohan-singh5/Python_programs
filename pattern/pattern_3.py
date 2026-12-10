'''
Q.1]

4 X 5

ABCDE
FGHIJ
KLMNO
PQRST

'''
"""
row = int(input("row: "))
col = int(input("col: "))
val = 1

for i in range(row):
    for j in range(col):
        print(chr(64+val),end=" ")
        val+=1
    print()
    
"""

'''
Q.2]

*
* *
* * *
* * * *
* * * * *

'''
"""
n = int(input("n: "))

for i in range(n):
    for j in range(n):
        if i>=j:
            print("*",end=" ")
        else:
            print(" ",end="")
    print()
"""

'''
Q.3]

*
  *
    *
      *
        *

'''
"""
n = int(input("n: "))

for i in range(n):
    for j in range(n):
        if i==j:
            print("*",end=" ")
        else:
            print(" ",end="")
    print()
"""

'''
Q.4]

* * * * *
  * * * *
    * * *
      * *
        *

'''
"""
n = int(input("n: "))

for i in range(n):
    for j in range(n):
        if i<=j:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
"""

'''
Q.5]

        *
      * *
    * * *
  * * * *
* * * * *

'''
"""
n = int(input("n: "))

for i in range(n):
    for j in range(n):
        if (i+j)>=n-1:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()

"""
'''
Q.6]

        *
      *
    *
  *
*

'''
"""
n = int(input("n: "))

for i in range(n):
    for j in range(n):
        if (i+j)==n-1:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()

"""
'''
Q.6]

* * * * *
* * * *
* * *
* *
*

'''
"""
n = int(input("n: "))

for i in range(n):
    for j in range(n):
        if (i+j)<=n-1:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()

"""



