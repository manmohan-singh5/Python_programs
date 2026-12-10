'''
Q.1]

n: 4

       *
     * * *
   * * * * *
 * * * * * * *

'''
# approach-1
"""
n = int(input("n: "))

for i in range(n):
    print('  '*(n-i-1) + "* "*(2*i+1))

"""
# approach-2
"""
n = int(input("n: "))
star = 1
space = 3

for i in range(n):

    for j in range(space):
        print(" ",end=" ")

    for k in range(star):
        print("*",end=" ")

    print()
    space -= 1
    star += 2

"""
# approach-3

"""
n = int(input("n: "))
star = 1


for i in range(n):

    for j in range(n-1-i):
        print(" ",end=" ")

    for k in range(star):
        print("*",end=" ")

    print()
    
    star += 2

"""

# approach-3
"""
n = int(input("n: "))
star = 1
space = n-1

for i in range(n):

    for j in range(space):
        print(" ",end=" ")

    for k in range(star):
        print("*",end=" ")

    print()
    space -= 1
    star += 2

"""

##################################################################
##################################################################
'''
Q.2]

n: 4

* * * * * * *
  * * * * *
    * * *
      *

'''
# approach-1
"""
n = int(input("n: "))
val = 1

for i in range(n):
    print('  '*(i) + ("*" + ' ') * (2*(n-i)-1))
    val += 1

"""

# approach-2
"""
n = int(input("n: "))
star = 2*n-1
space = 0


for i in range(1,n+1):

    for j in range(space):
        print(" ",end=" ")

    for k in range(star):
        print("*",end=" ")

    print()
    space += 1
    star -= 2
    
"""
# approach-3
"""
n = int(input("n: "))

for i in range(n):

    for j in range(i):
        print(" ",end=" ")

    for k in range(2*(n-i)-1):
        print("*",end=" ")

    print()  

"""
'''
n: 4

1 1 1 1 1 1 1 
  2 2 2 2 2 
    3 3 3 
      4 
'''
"""
n = int(input("n: "))
val = 1

for i in range(n):
    print('  '*(i) + (str(val) + ' ') * (2*(n-i)-1))
    val += 1

"""
##################################################################
##################################################################
'''
Q.3]

n: 4

* * * * * 
  * * * * * 
    * * * * * 
      * * * * * 

'''
"""
n = int(input("n: "))

for i in range(n):

    for j in range(i):
        print(" ",end=" ")

    for k in range(2*(n-1)-1):
        print("*",end=" ")

    print()  

"""
##################################################################
##################################################################
'''
Q.4]

n: 4

*
* *
* * *
* * * *

'''
# approach-1
"""
n = int(input("n: "))

for i in range(n+1):

    for j in range(i):
        print("*",end=" ")
    print()

"""
# approach-2
"""
n = int(input("n: "))

for i in range(n+1):
    print("* " * i)

"""

##################################################################
##################################################################
'''
Q.5]

n: 4

      *
    * *
  * * *
* * * *

'''
# approach-1
"""
n = int(input("n: "))

for i in range(n):
    print('  '*(n-i-1) + "* "*(2*i+1))
  
"""
    


##################################################################
##################################################################
'''
Q.6]

n: 4

* * * *
* * *
* *
*

'''
# approach-1
"""
n = int(input("n: "))


for i in range(n,0,-1):
    print(' ',end=" ")

    for j in range(i):
        print("*",end=" ")
    print()

"""
##################################################################
##################################################################
'''
Q.7]

n: 4

* * * *
  * * *
    * *
      *
'''
# approach-1












