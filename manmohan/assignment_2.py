'''
Q.28]

n: 4

         1
       2
     3
   4

'''
"""
n = int(input("n: "))
val = 1
for i in range(n):
    for j in range(n):
        if (i+j)==n-1:
            print(val,end=" ")
        else:
            print(" ",end=" ")
    print()
    val += 1
  
"""

'''
Q.29]

n: 4

         A
       B
     C
   D

'''
"""
n = int(input("n: "))
val = 1
for i in range(n):
    for j in range(n):
        if (i+j)==n-1:
            print(chr(64+val),end=" ")
        else:
            print(" ",end=" ")
    print()
    val += 1

"""
'''
Q.30]

n: 4

         4
       3
     2
   1

'''
"""
n = int(input("n: "))
val = 4
for i in range(n):
    for j in range(n):
        if (i+j)==n-1:
            print(val,end=" ")
        else:
            print(" ",end=" ")
    print()
    val -= 1
    
"""

'''
Q.31]

n: 4

         Z
       Y
     X
   W

'''
"""
n = int(input("n: "))
val = 25
for i in range(n):
    for j in range(n):
        if (i+j)==n-1:
            print(chr(65+val),end=" ")
        else:
            print(" ",end=" ")
    print()
    val -= 1
  
"""
'''
Q.32]

n: 4

         D
       C
     B
   A

'''
"""
n = int(input("n: "))
val = 4
for i in range(n):
    for j in range(n):
        if (i+j)==n-1:
            print(chr(64+val),end=" ")
        else:
            print(" ",end=" ")
    print()
    val -= 1

"""
'''
Q.33]

n: 4

         1
       *
     2
   *

'''
"""
n = int(input("n: "))
val = 1
for i in range(n):
    for j in range(n):
        if (i+j)==n-1:
            if i%2==0:
                print(val,end=" ")
            else:
                print("*",end=" ")
                val += 1
        else:
            print(" ",end=" ")
    print()

"""   

'''
Q.34]

n: 4

         A
       B B
     C C C
   D D D D

'''
"""
n = int(input("n: "))
val = 1
for i in range(n):
    for j in range(n):
        if (i+j)>=n-1:
            print(chr(65+i),end=" ")
        else:
            print(" ",end=" ")
    print()

"""
'''
Q.35]

n: 4

         A
       A B
     A B C
   A B C D

'''
"""
n = int(input("n: "))
val = 1
for i in range(n):
    for j in range(n):
        if (i+j)>=n-1:
            print(chr(64+val),end=" ")
            val += 1
        else:
            print(" ",end=" ")
    print()
    val = 1
   
"""
'''
Q.36]

n: 4

         D
       C C
     B B B
   A A A A

'''
"""
n = int(input("n: "))
val = 4
for i in range(n):
    for j in range(n):
        if (i+j)>=n-1:
            print(chr(64+val),end=" ")
        else:
            print(" ",end=" ")
    print()
    val -= 1
   
"""

'''
Q.37]

n: 4

         D
       D C
     D C B
   D C B A

'''
"""
n = int(input("n: "))
val = 4
for i in range(n):
    for j in range(n):
        if (i+j)>=n-1:
            print(chr(64+val),end=" ")
            val -= 1
        else:
            print(" ",end=" ")
    print()
    val = 4

"""   
'''
Q.38]

n: 4

         Z
       Z Y
     Z Y X
   Z Y X W

'''
"""
n = int(input("n: "))
val = 25
for i in range(n):
    for j in range(n):
        if (i+j)>=n-1:
            print(chr(65+val),end=" ")
            val -= 1
        else:
            print(" ",end=" ")
    print()
    val = 25
   
"""
'''
Q.39]

n: 4

         Z
       Y Y
     X X X
   W W W W

'''
"""
n = int(input("n: "))
val = 25
for i in range(n):
    for j in range(n):
        if (i+j)>=n-1:
            print(chr(65+val),end=" ")
        else:
            print(" ",end=" ")
    print()
    val -= 1
 
"""  
'''
Q.40]

n: 4

         1
       2 2
     3 3 3
   4 4 4 4

'''
"""
n = int(input("n: "))
val = 1
for i in range(n):
    for j in range(n):
        if (i+j)>=n-1:
            print(val,end=" ")
        else:
            print(" ",end=" ")
    print()
    val += 1
   
"""
'''
Q.41]

n: 4

         1
       1 2
     1 2 3
   1 2 3 4

'''
"""
n = int(input("n: "))
val = 1
for i in range(n):
    for j in range(n):
        if (i+j)>=n-1:
            print(val,end=" ")
            val += 1
        else:
            print(" ",end=" ")
    print()
    val = 1
   
"""
'''
Q.42]

n: 4

         4
       3 3 
     2 2 2
   1 1 1 1

'''
"""
n = int(input("n: "))
val = 4
for i in range(n):
    for j in range(n):
        if (i+j)>=n-1:
            print(val,end=" ")
        else:
            print(" ",end=" ")
    print()
    val -= 1
   
"""
'''
Q.43]

n: 4

         4
       4 3
     4 3 2
   4 3 2 1

'''
"""
n = int(input("n: "))
val = 4
for i in range(n):
    for j in range(n):
        if (i+j)>=n-1:
            print(val,end=" ")
            val -= 1
        else:
            print(" ",end=" ")
    print()
    val = 4

"""
'''
Q.44]

n: 4

1 1 1 1
2 2 2
3 3
4

'''
"""
n = int(input("n: "))
val = 1
for i in range(n):
    for j in range(n):
        if (i+j)<=n-1:
            print(val,end=" ")
        else:
            print(" ",end=" ")
    print()
    val += 1
   
"""
'''
Q.45]

n: 4

1 2 3 4
1 2 3
1 2
1

'''
"""
n = int(input("n: "))
val = 1
for i in range(n):
    for j in range(n):
        if (i+j)<=n-1:
            print(val,end=" ")
            val += 1
        else:
            print(" ",end=" ")
    print()
    val = 1
   
"""

'''
Q.46]

n: 4

4 3 2 1
4 3 2
4 3
4

'''
"""
n = int(input("n: "))
val = 4
for i in range(n):
    for j in range(n):
        if (i+j)<=n-1:
            print(val,end=" ")
            val -= 1
        else:
            print(" ",end=" ")
    print()
    val = 4

""" 
'''
Q.47]

n: 4

A B C D
A B C
A B
A

'''
"""
n = int(input("n: "))
val = 1
for i in range(n):
    for j in range(n):
        if (i+j)<=n-1:
            print(chr(64+val),end=" ")
            val += 1
        else:
            print(" ",end=" ")
    print()
    val = 1

"""
'''
Q.48]

n: 4

A A A A
B B B
C C
D

'''
"""
n = int(input("n: "))
val = 1
for i in range(n):
    for j in range(n):
        if (i+j)<=n-1:
            print(chr(64+val),end=" ")
        else:
            print(" ",end=" ")
    print()
    val += 1

"""
'''
Q.49]

n: 4

Z Z Z Z
Y Y Y
X X
W

'''
"""
n = int(input("n: "))
val = 26
for i in range(n):
    for j in range(n):
        if (i+j)<=n-1:
            print(chr(64+val),end=" ")
        else:
            print(" ",end=" ")
    print()
    val -= 1

"""
'''
Q.50]

n: 4

Z Y X W
Z Y X
Z Y
Z

'''
"""
n = int(input("n: "))
val = 26
for i in range(n):
    for j in range(n):
        if (i+j)<=n-1:
            print(chr(64+val),end=" ")
            val -= 1
        else:
            print(" ",end=" ")
    print()
    val = 26

"""
'''
Q.51]

n: 4

D D D D
C C C 
B B 
A 

'''
"""
n = int(input("n: "))
val = 4
for i in range(n):
    for j in range(n):
        if (i+j)<=n-1:
            print(chr(64+val),end=" ")
            
        else:
            print(" ",end=" ")
    print()
    val -= 1

"""
'''
Q.52]

n: 4

D C B A
D C B
D C
D

'''
"""
n = int(input("n: "))
val = 4
for i in range(n):
    for j in range(n):
        if (i+j)<=n-1:
            print(chr(64+val),end=" ")
            val -= 1
        else:
            print(" ",end=" ")
    print()
    val = 4

"""
'''
Q.53]

n: 4

1 * 2 *
3 * 4
* 5 
*

'''

n = int(input("n: "))
val = 1
for i in range(n):
    for j in range(n):
        if (i+j)<=n-1:
            if j%2==0:
                print(val,end=" ")
            else: 
                print("*",end=" ")
                val += 1
        else:
            print(" ",end=" ")
    print()
   

'''
Q.48]

n: 4

A B C D
E F G
H I
J

'''
"""
n = int(input("n: "))
val = 1
for i in range(n):
    for j in range(n):
        if (i+j)<=n-1:
            print(chr(64+val),end=" ")
            val += 1
        else:
            print(" ",end=" ")
    print()
    
"""

