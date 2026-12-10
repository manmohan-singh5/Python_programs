'''
Q.1]
n: 4

       1
     2 2 2
   3 3 3 3 3
 4 4 4 4 4 4 4

'''
"""
n = int(input("n: "))
star = 1
space = 3

for i in range(1,n+1):

    for j in range(space):
        print(" ",end=" ")

    for k in range(star):
        print(i,end=" ")

    print()
    space -= 1
    star += 2

"""

'''
Q.2]
n: 4

       1
     1 2 3
   1 2 3 4 5
 1 2 3 4 5 6 7

'''
"""
n = int(input("n: "))
star = 1
space = 3

for i in range(1,n+1):

    for j in range(space):
        print(" ",end=" ")

    for k in range(1,star+1):
        print(k,end=" ")

    print()
    space -= 1
    star += 2

"""
'''
Q.3]
n: 4

       4
     3 3 3
   2 2 2 2 2
 1 1 1 1 1 1 1

'''
"""
n = int(input("n: "))
star = 1
space = 3
val = 4

for i in range(n):

    for j in range(space):
        print(" ",end=" ")

    for k in range(star):
        print(val,end=" ")

    print()
    space -= 1
    star += 2
    val -= 1

"""
'''
Q.4]
n: 4

       4
     4 3 2
   4 3 2 1 0
 4 3 2 1 0 4 3

'''
"""
n = int(input("n: "))
star = 1
space = 3
val = 4

for i in range(1,n+1):

    for j in range(space):
        print(" ",end=" ")

    for k in range(star):
        print(val,end=" ")
        val -= 1

        if val<0:val=4

    print()
    space -= 1
    star += 2
    val = 4

"""
'''
Q.5]
n: 4

       A
     B B B
   C C C C C
 D D D D D D D 

'''
"""
n = int(input("n: "))
star = 1
space = 3
val = 1

for i in range(1,n+1):

    for j in range(space):
        print(" ",end=" ")

    for k in range(star):
        print(chr(64+val),end=" ")

    print()
    space -= 1
    star += 2
    val += 1

"""
'''
Q.6]
n: 4

       D
     C C C
   B B B B B
 A A A A A A A 

'''
"""
n = int(input("n: "))
star = 1
space = 3
val = 4

for i in range(1,n+1):

    for j in range(space):
        print(" ",end=" ")

    for k in range(star):
        print(chr(64+val),end=" ")

    print()
    space -= 1
    star += 2
    val -= 1

    """
###########################################################################
'''
Q.7]
n: 4

1 1 1 1 1 1 1
  2 2 2 2 2
    3 3 3
      4

'''
"""
n = int(input("n: "))
star = 2*n-1
space = 0
val = 1

for i in range(1,n+1):

    for j in range(space):
        print(" ",end=" ")

    for k in range(star):
        print(val,end=" ")

    print()
    space += 1
    star -= 2
    val += 1

"""

'''
Q.8]
n: 4

1 2 3 4 5 6 7
  1 2 3 4 5
    1 2 3
      1

'''
"""
n = int(input("n: "))
star = 2*n-1
space = 0
val = 1

for i in range(1,n+1):

    for j in range(space):
        print(" ",end=" ")

    for k in range(star):
        print(val,end=" ")
        val += 1

    print()
    space += 1
    star -= 2
    val = 1

"""

'''
Q.9]

n: 4

D D D D D D D 
  C C C c C
    B B B 
      A

'''
"""
n = int(input("n: "))
char = 2*n-1
space = 0
val = 4

for i in range(1,n+1):

    for j in range(space):
        print(" ",end=" ")

    for k in range(char):
        print(chr(64+val),end=" ")
        

    print()
    space += 1
    char -= 2
    val -= 1

"""  

'''
Q.10]

n: 4

         A 
       B C D
     E F G H I
   J K L M N O P

'''
"""
n = int(input("n: "))
char = 1
space = 3
step = 1
for i in range(1,n+1):
    print("  " * (space),end=" ")

    for j in range(step):
        print(chr(64+char),end=' ')
        char += 1

    print()
    space -= 1
    step += 2
    
"""

'''
Q.11]

n: 4

            1
          2 3 4
        5 6 7 8 9
      1 2 3 4 5 6 7 

'''
"""
n = int(input("n: "))

num = 1
space = 3
step = 1
for i in range(1,n+1):
    print("  " * (space),end=" ")

    for j in range(step):
        print(num,end=" ")
        num += 1

        if num>9:num=1
    print()
    space -= 1
    step += 2

"""

'''
Q.12]

n: 4

Z Y X W V U T 
  S R Q P O
    N M L
      K

'''
"""
n = int(input("n: "))
char = 2*n-1
space = 0
val = 25

for i in range(1,n+1):
    print('  ' * (space),end=' ')

    for j in range(char):
        print(chr(65+val),end=' ')
        val -= 1

    print()
    space += 1
    char -= 2

"""

###################################################
###################################################
'''
Q.13]

n: 4

              1
            * * *
          2 2 2 2 2
        * * * * * * * 

'''

'''
Q.14]

n: 4

              1
            * 2 *
          3 * 4 * 5
        * 6 * 7 * 8 * 

'''










































