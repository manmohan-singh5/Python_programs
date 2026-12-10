# check weather a number is prime or not.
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
 

# check weather a number is prime or not.
"""
n = int(input("Enter the value: "))
count = 0
for i in range(1,n+1): 
    if n%i==0:
        count += 1

if count == 2:
    print("Prime number...")
else:
    print("Not a prime number...")

"""

# check weather a number is prime or not within the range.
"""
n = int(input("Enter the value: "))
l = []
count = 0
for i in range(1,n+1):
    cnt_factor = 0

    for j in range(1,i+1): 
        if i%j==0:
            cnt_factor += 1

    if cnt_factor == 2:
        count += 1
        l.append(i)

print("Prime number...",l)
print("Total count...",count)

"""


# check weather a number is perfect or not.

n = int(input("Enter the value: "))

factor_sum = 0

for i in range(1,n): 
    if n%i==0:
        factor_sum += i 

if factor_sum == n:
    print("Perfect number...")
else:
    print("Not a Perfect number...")


# check weather a number is perfect or not within the range.
"""
n = int(input("Enter the value: "))

l = []
factor_sum = 0

for i in range(n):
    count_factor = 0
    for j in range(1,n): 
        if i%j==0:
            factor_sum += i 

    if factor_sum == n:
        print("Perfect number...")
    else:
        print("Not a Perfect number...")

"""
# WAP to count the number of digit in a given number.
# with using len() and str() (type casting)
"""
n = int(input("Enter the digits: "))
print(len(str(n)))

cnt = 0

while n > 0:
    cnt += 1
    n = n//10

print(cnt)

"""
# WAP to count the number of digit in a given number.
# without using any built-in function and type casting
"""
n = int(input("Enter the digits: "))
print(len(str(n)))

cnt = 0
# sum = 0
while n > 0:
    cnt += 1
    n = n//10
    # sum += n
print(cnt)
# print('sum: ',sum)

"""

# WAP to find the sum of digits in a given numbers.
"""
n = int(input("Enter the digits: "))
sum = 0
while n>0:
    digit = n%10
    sum = sum + digit
    n = n//10
print('sum: ',sum)

"""