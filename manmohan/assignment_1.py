'''
Q.1]

n: 4

1
2 2
3 3 3
4 4 4 4

'''
"""
n = int(input("n: "))

for i in range(1,n+1):
    for j in range(n):
        if i>j:
            print(i,end=" ")
        else:
            print(" ",end="")
    print()

"""

'''
Q.2]

n: 4

1
1 2
1 2 3
1 2 3 4

'''
"""
n = int(input("n: "))

for i in range(1,n+1):
    for j in range(1,n+1):
        if i>=j:
            print(j,end=" ")
        else:
            print(" ",end="")
    print()

"""

'''
Q.3]

n: 4

1
2 3
4 5 6
7 8 9 1

'''
"""
n = int(input("n: "))
val = 1
for i in range(1,n+1):
    for j in range(1,n+1):
        if i>=j:
            print(val,end=" ")
            val += 1

            if val>9:val=1
        else:
            print(" ",end="")
    print()

"""

'''
Q.4]

n: 4

A
B B
C C C
D D D D 

'''
"""
n = int(input("n: "))

for i in range(1,n+1):
    for j in range(n):
        if i>j:
            print(chr(64+i),end=" ")
        else:
            print(" ",end="")
    print()

"""

'''
Q.5]

n: 4

A
A B
A B C
A B C D 

'''
"""
n = int(input("n: "))

for i in range(1,n+1):
    for j in range(1,n+1):
        if i>=j:
            print(chr(64+j),end=" ")
        else:
            print(" ",end="")
    print()

"""

'''
Q.6]
n: 4

A
B C
D E F
G H I J

'''
"""
n = int(input("n: "))
val = 1
for i in range(1,n+1):
    for j in range(1,n+1):
        if i>=j:
            print(chr(64+val),end=" ")
            val += 1

            if val>26:val=1
        else:
            print(" ",end="")
    print()

"""

'''
Q.7]

n: 4

4
3 3
2 2 2
1 1 1 1

'''
"""
n = int(input("n: "))
val = n

for i in range(n):
    for j in range(n):
        if i>=j:
            print(val,end=" ")
        else:
            print(" ",end="")
    print()
    val -= 1

"""

'''
Q.8]

n: 4

4
4 3
4 3 2
4 3 2 1


'''
"""
n = int(input("n: "))
val = n

for i in range(n):
    for j in range(n):
        if i>=j:
            print((val-j),end=" ")
        
        else:
            print(" ",end="")
            #if val<=9:val=1
    print()

"""
    

'''
Q.9]

n: 4

Z
Y Y
X X X
W W W W

'''
"""
n = int(input("n: "))
val = 1

for i in range(n):
    for j in range(n):
        if i>=j:
            print(chr(89+val),end=" ")
        else:
            print(" ",end="")
    print()
    val -= 1

"""

'''
Q.10]

n: 4

D
C C
B B B
A A A A

'''
"""
n = int(input("n: "))
val = n

for i in range(n):
    for j in range(n):
        if i>=j:
            print(chr(64+val),end=" ")
        else:
            print(" ",end="")
    print()
    val -= 1

"""


'''
Q.11]

n: 4

D
D C
D C B
D C B A

'''
"""
n = int(input("n: "))
val = n

for i in range(n):
    for j in range(n):
        if i>=j:
            print(chr(64+val),end=" ")
            val -= 1
        else:
            print(" ",end="")
    print()
    val = n
    
"""

'''
Q.12]

n: 4

D
C B
A D C 
B A D C

'''
"""
n = int(input("n: "))
val = 4
for i in range(1,n+1):
    for j in range(1,n+1):
        if i>=j:
            print(chr(64+val),end=" ")
            val -= 1

            if val<1:val=4
        else:
            print(" ",end="")
    print()

"""
######################################################################################
# another type pattern
'''
Q.13]

n: 4

A A A A 
  B B B
    C C
      D

'''
"""
n = int(input("n: "))

for i in range(n):
    for j in range(n):
        if i<=j:
            print(chr((65+i)),end=" ")
        else:
            print(" ",end=" ")
    print()
    
"""

'''
Q.14]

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
        if i<=j:
            print(chr((64+val)),end=" ")
            val += 1
        else:
            print(" ",end=" ")
    print()
    val = 1
    
"""

'''
Q.15]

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
        if i<=j:
            print(chr((64+val)),end=" ")
            val += 1
        else:
            print(" ",end=" ")
    print()

"""    

'''
Q.16]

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
        if i<=j:
            print(val,end=" ")
            
        else:
            print(" ",end=" ")
    print()
    val += 1

"""

'''
Q.17]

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
        if i<=j:
            print(val,end=" ")
            val += 1
            
        else:
            print(" ",end=" ")
    print()
    val = 1

"""

'''
Q.18]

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
        if i<=j:
            print(val,end=" ")
            val -= 1
            
        else:
            print(" ",end=" ")
    print()
    val = 4

"""

'''
Q.19]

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
        if i<=j:
            print(chr(64+val),end=" ")
            
        else:
            print(" ",end=" ")
    print()
    val -= 1

"""
'''
Q.20]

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
        if i<=j:
            print(chr(64+val),end=" ")
            val -= 1
        else:
            print(" ",end=" ")
    print()
    val = 4

"""

'''
Q.21]

n: 4

Z Y X W
  Y X W
    X W
      W

'''
"""
n = int(input("n: "))
val = 25
for i in range(n):
    for j in range(n):
        if i<=j:
            print(chr(65+val),end=" ")
            val -= 1
        
        else:
            print(" ",end=" ")
    print()
    val = 24
    val -= i
   
"""

'''
Q.22]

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
        if i==j:
            print(val,end=" ")
        else:
            print(" ",end=" ")
    print()
    val += 1

"""   

'''
Q.23]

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
        if i==j:
            print(val,end=" ")
        else:
            print(" ",end=" ")
    print()
    val -= 1

"""

'''
Q.24]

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
        if i==j:
            print(chr(64+val),end=" ")
        else:
            print(" ",end=" ")
    print()
    val += 1

"""
'''
Q.25]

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
        if i==j:
            print(chr(64+val),end=" ")
        else:
            print(" ",end=" ")
    print()
    val -= 1

"""

'''
Q.26]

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
        if i==j:
            print(chr(65+val),end=" ")
        else:
            print(" ",end=" ")
    print()
    val -= 1

"""

'''
Q.27]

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
        if i==j:
            if i%2==0:
                print(val,end=" ")
            else:
                print("*",end=" ")
                val += 1
        else:
            print(" ",end=" ")
    print()
   
"""   
   
