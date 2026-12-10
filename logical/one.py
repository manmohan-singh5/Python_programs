# WAP to print the sum of first 5 natural numbers.

"""
n = int(input("Enter the value: "))
s = 0

for i in range(1,n+1):
    s += i

print(s)

"""

# WAP to print the sum of sequence from number 1 to n.
"""
n = int(input("Enter the value: "))
s = 0

for i in range(1,n+1):
    s += i
    print(s,end=' ')

"""
# WAP to find the sum of even number from 1 to n.

"""n = int(input("Enter the value: "))
s = 0

for i in range(1,n+1):
    if i%2==0:
        s += i
print(s)

"""

# WAP to find the sum of odd number from 1 to n.
"""
n = int(input("Enter the value: "))
s = 0

for i in range(1,n+1):
    if i%2!=0:
        s += i
print(s)

"""
# WAP to print the sum of numbers from 1 to n which are multiples of 2 but not 3.
"""
n = int(input("Enter the value: "))
s = 0

for i in range(1,n+1):
    if i%2 == 0 and i%3 != 0:
        s += i
print(s)
"""
# WAP to find the product of the numbers from 1 to n
"""
n = int(input("Enter the value: "))
p = 1

for i in range(1,n+1):
    p *= i
print(p)

"""

# WAP to find the product sequence of the numbers from 1 to n
"""
n = int(input("Enter the value: "))
p = 1

for i in range(1,n+1):
    p *= i
    print(p,end=' ')

"""

# WAP to find the product of odd numbers from 1 to n
"""
n = int(input("Enter the value: "))
p = 1

for i in range(1,n+1):
    if i%2!=0:
        p *= i
print(p)

"""

# WAP to find the product sequence of odd numbers from 1 to n
"""
n = int(input("Enter the value: "))
p = 1

for i in range(1,n+1):
    if i%2!=0:
        p *= i
        print(p,end=' ')

"""
# WAP to find the factorial of given numbers.
'''
5! ==> 5 * 4 * 3 * 2 * 1 = 120  

'''
"""
n = int(input("Enter the value: "))
f = 1

for i in range(n,0,-1): 
    f *= i
print(f,end=' ')

"""
# same programe another approach
"""
n = int(input("Enter the value: "))
f = 1

for i in range(n,0,-1): 
    f *= i
    print(i,end=' ')
print('=',f,end='')

"""
# WAP to find the factorial sequense of given numbers.
"""
n = int(input("Enter the value: "))
f = 1

for i in range(n,0,-1): 
    f *= i
    print(f,end=' ')

"""
# WAP to find the factors of a given numbers.
""" 
n = int(input("Enter the value: "))
print(n,end=' ==> ')

for i in range(1,n+1): 
    if n%i==0:
        print(i,end=' ')

"""

# WAP to find the count the factors of a given numbers.
"""
n = int(input("Enter the value: "))
print(n,end=' ==> ')
count = 0
for i in range(1,n+1): 
    if n%i==0:
        print(i,end=' ')
        count += 1
print('\ncount is: ',count)

"""

# WAP to find the count the factors of a given numbers.
"""
n = int(input("Enter the value: "))
l = []
count = 0
for i in range(1,n+1): 
    if n%i==0:
        count += 1
        l.append(i)
print(f'Factors of {n}:{l}')
print(f'Count of factors of {n} is {count}')

"""

# WAP to check the given numbers is prime or not.
"""
n = int(input("Enter the value: "))
l = []
count = 0
for i in range(1,n+1): 
    if n%i==0:
        count += 1

if count == 2:
    print("Prime number...")
else:
    print("Not a prime number...")

"""
# WAP to find all the prime numbers between 1 to n.












