# print n number of natural numbers
"""
n = int(input("n: "))
for i in range(1,n+1):
    print(i,end=" ")

"""
# print n number of even number
"""
n = int(input("n: "))
for i in range(1,2*n+1):
    if i%2==0:
        print(i,end=" ")

"""

# print n number of odd number
"""
n = int(input("n: "))
for i in range(1,2*n+1):
    if i%2!=0:
        print(i,end=" ")
"""

# 2 4 6 8 10

"""
n = int(input("n: "))
for i in range(1,n+1):
    print(2*i,end=" ")

"""
# 1 3 5 7 9
"""
n = int(input("n: "))
for i in range(1,n+1):
    print(2*i-1,end=" ")

"""    

# 1 4 9 16 25
"""
n = int(input("n: "))
for i in range(1,n+1):
    print(i*i,end=" ")
    #print(i**2,end=" ") # another approach
    
"""

# 0 1 0 2 0 3 0 4 0 5
"""
n = int(input("n: "))
val = 1

for i in range(n):
    if i%2==0:
        print(0,end=' ')
    else:
        print(val,end=" ")
        val += 1

"""
# 1 0 2 0 3 0 4 0 5
"""
n = int(input("n: "))
val = 1

for i in range(n):
    if i%2!=0:
        print(0,end=' ')
    else:
        print(val,end=" ")
        val += 1

"""
# 2 1 4 3 6 5 8 7 .....
"""
n = int(input("n: "))
e_val = 2
o_val = 1

for i in range(n):
    if i%2!=0:
        print(o_val,end=' ')
        o_val += 2
    else:
        print(e_val,end=" ")
        e_val += 2
  """
# another approach
"""
n = int(input("n: "))

for i in range(n):
    if i%2!=0:
        print(i,end=' ')
        
    else:
        print(i+2,end=" ")
     
"""   

# print n number of prime number series
# 2 3 5 7 11 13 17 19....
"""
n = int(input("n: "))

for num in range(2, n + 1):
    prime = True

    for i in range(2, num):
        if num % i == 0:
            prime = False
            break

    if prime:
        print(num,end=' ')

"""
        

# print n number of fibonic number series

# 0 1 1 2 3 5 8 13 21......(this is fibonicas series)
"""
n = int(input("n: "))
a = 0
b = 1 

for i in range(n):
    print(a,end=" ")
    c = a+b
    a = b
    b = c
"""
# another approach
"""
n = int(input("n: "))
a,b = 0,1 # another way to initialize the variable

for i in range(n):
    print(a,end=" ")

    a,b=b,a+b 

"""

# armstrong number series
n = input("n: ")
l = len(n)
print(l)
for i in n:
    print(i)
    

# strong number series

# perfect number series

# palindrome number series

# prime number series

################################################################################################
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