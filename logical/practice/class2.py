# check whether a number is prime or not
"""
n = int(input("n: "))
count = 0

for i in range(1,n+1):
    if n%i == 0:
        count += 1

if count == 2:
    print("Prime")
else:
    print("Not prime")
    
"""
# another approach
"""
n = int(input("n: "))
count = 0
lc = 0
for i in range(2,n//2+1):
    lc += 1
    if n%i == 0:
        count += 1
           
if count == 2:
    print("Prime")
else:
    print("Not prime")

print("Loop is running:",lc)

"""
# another approach
"""
n = int(input("n: "))
count = 0
lc = 0
for i in range(2,n//2+1):
    lc += 1
    if n%i == 0:
        count += 1
        break

if count == 0:
    print("Prime")
else:
    print("Not prime")

# print("Loop is running:",lc)

"""

# another approach best approach
"""
n = int(input("n: "))
count = 0

for i in range(2,n//2+1):
    if n%i == 0:
        count += 1
        break

if count == 0:
    print("Prime")
else:
    print("Not prime")

#print("Loop is running:",count)

"""
# same program another approach
"""
import math

n = int(input("n: "))
count = 0

for i in range(2,n//2+1):
    if n%i == 0:
        count += 1
        break

if count == 0:
    print("Prime")
else:
    print("Not prime")
"""

# WAP to print the n number of prime numbers.
"""
n = int(input("n: "))

val = 2

while val<=n:
    count = 0
    for i in range(2,val//2+1):
        if val%i == 0:
            count += 1
            break

    if count == 0:
        print(val,end=" ")

    val += 1
    
"""
# WAP to print the n number of prime numbers.
"""
n = int(input("n: "))
count = 0
val = 2

while n!=count:
    c = 0
    for i in range(2,val//2+1):
        if val%i == 0:
            c += 1
            break
    if c == 0:
        print(val,end=" ")
        count += 1
    val += 1
    
"""
# WAP to count the number of digits.

"""
n = int(input("n: "))
# print("Entered number: ",n)
count = 0
while n>0:
    digit = n%10
    count += 1
    n = n//10

print("Total number of digits: ",count)

"""
# same program another aproach
"""
n = int(input("n: "))
count = 0
while n>0:
    count += 1
    n = n//10

print("Total number of digits: ",count)

"""
# same program with the help of function
"""
def count_digit(n):
    return len(str(abs(n)))

print(count_digit(123234))
"""
# WAP to find the sum of digit of any number.
"""
n = int(input("n: "))
res = 0
while n>0:
    rem = n%10
    res = res + rem
    n = n//10

print("Total sumr of digits: ",res)

"""

# same program with the help of function
"""
def sum_of_digit(n):
    res = 0
    for i in str(n):
        res += int(i)
    return res

print(sum_of_digit(123234))

"""
# same program using list comprehension
"""
def sum_of_digits(n):
    return sum([int(i) for i in str(n)])

print(sum_of_digits(123))
"""

# WAP to check whether a number is armstrong or not
"""
n = int(input("n: "))
original_num = n
res = len(str(n))
count = 0
sum = 0
while n>0:
    digit = n%10
    # count += 1
    sum = sum + digit ** res
    n = n//10

if sum == original_num:
    print("Armstrong number: ",sum)
else:
    print("Not Armstrong number: ",sum)
"""

# WAP to product of digits of n.

n = int(input("n: "))
product = 1
while n>0:
    digit = n % 10
    product *= digit
    n = n//10
print("Product of digits: ",product)

# WAP to find the sum of even digits of n.

# WAP to 


# sum of odd digits
"""
def sum_of_digits(n):
    return sum([int(i) for i in str(n) if int(i)%2==0 ])

print(sum_of_digits(1234))
"""

# sum of odd digits
"""
def sum_of_digits(n):
    return sum([int(i) for i in str(n) if int(i)%2!=0])

print(sum_of_digits(1234))
"""






