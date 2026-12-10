'''
Q.1]

n: 4

*
* *
* * *
* * * *
* * *
* *
*


'''

"""
n = int(input("n: "))

for i in range(n-1,-n,-1):
    for j in range(n-abs(i)):
        print("*",end=' ')
    print()
    
"""
# another approach
"""
n = int(input("n: "))

for i in range(n-1,-n,-1):
    print("* "*(n-abs(i)))
"""
'''
Q.1]

n: 4

             *
           * *
         * * *
       * * * *
         * * *
           * *
             *


'''
"""
n = int(input("n: "))

for i in range(n-1,-n,-1):
    for k in range(abs(i)):
        print(" ",end=' ')
    
    for j in range(n-abs(i)):
        print("*",end=" ")
    print()

"""
# using another approach
"""
n = int(input("n: "))

for i in range(n-1,-n,-1):
    print(" "*abs(i) + "*"*(n-abs(i)))

"""
'''
Q.3]

n: 5
    * 
   * * 
  * * * 
 * * * * 
* * * * * 
 * * * * 
  * * * 
   * * 
    * 
'''
"""
n = int(input("n: "))

for i in range(n-1,-n,-1):
    print(" "*(abs(i)) + "* "*(n-abs(i)))

"""

'''
Q.4]

n: 5
    
* * * * *
*       *
*       *
*       *
* * * * *

'''

'''
Q.5]

n: 5
    
* * * * *
*       *
*       *
*       *
* * * * *

'''

'''
# logic for pattern program

n: 5

     1 
    1 1 
   1 2 1 
  1 3 3 1 
 1 4 6 4 1 

'''
"""
n = int(input("n: "))

for i in range(n):
    
"""
"""
import math
print(math.comb(0,0))
print(math.comb(1,0))
print(math.comb(1,1))
print(math.comb(2,0))
print(math.comb(2,1))
print(math.comb(2,2))
print(math.comb(3,0))
print(math.comb(3,1))
print(math.comb(3,2))
print(math.comb(3,3))
"""

'''
n: 5

     1 
    1 1 
   1 2 1 
  1 3 3 1 
 1 4 6 4 1 

'''
"""
import math

n = int(input("n: "))

for i in range(n):
    print(" "*(n-1-i),end=" ")
    for j in range(i+1):
        print(math.comb(i,j),end=" ")
    print()


"""