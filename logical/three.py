# WAP to check the number is Armstrong or not.
# 153 ==> (1^3 + 5^3 + 3^3 == 153)
"""
n = int(input("n: "))
original = n
res = len(str(n))
sum = 0
while n>0:
    digit = n % 10
    sum = sum + (digit ** res)
    n = n//10

if original == sum:
    print("Armstrong number...")
else:
    print("Not Armstrong number...")

"""


# WAP to print the 0 to n which  numbers are  Armstrong number.
"""
n = int(input("n: "))

for i in range(1,n+1):
    original = i
    res = len(str(i))
    sum = 0
    while i>0:
        digit = i % 10
        sum = sum + (digit ** res)
        i = i//10

    if original == sum:
        print(original,end=" ")

"""
# WAP to print the n  number of  Armstrong number.XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
"""
n = int(input("n: "))
count = 0

while n!=count:
    c = 0
    for i in range(1,n+1):
        original = i
        res = len(str(i))
        sum = 0
        while i>0:
            digit = i % 10
            sum = sum + (digit ** res)
            i = i//10
            c += 1
            break

        if c == 0:
            print(original,end=" ")

"""
# WAP to find the number is strong or not.
"""
n = int(input("n: "))
original = n
sum = 0
while n>0:
    digit = n % 10
    fact = 1
    for i in range(1,digit+1):
        fact = fact*i
    sum = sum + fact
    n = n // 10    

if original == sum:
    print("Strong number...")
else:
    print("Not Strong number...")

print("sum: ",sum)

"""
# WAP to find the 1 t n number of strong number.
"""
n = int(input("n: "))

for num in range(1,n+1):
    original = num
    sum = 0
    while num>0:
        digit = num % 10
        fact = 1
        for i in range(1,digit+1):
            fact = fact*i
        sum = sum + fact
        num = num // 10    

    if original == sum:
        print(original,end=" ")
 
"""  


# WAP to find the number is perfect or not.

# using while loop
"""
n = int(input("n: "))
i = 1
sum = 0
while i<n:
    if n%i==0:
        sum = sum + i
    i += 1
if sum == n:
    print(sum,"IS a perfect number...")
else:
    print("Not a perfect nummber...")
    
"""
# using for loop
"""
n = int(input("n: "))
sum = 0

for i in range(1,n):
    if n%i==0:
        sum = sum + i
if sum == n:
    print(sum,"IS a perfect number...") 
else:
    print("Not a perfect nummber...")
    
"""


# check the given number is a palindrome or not.

n = int(input("n: "))
original = n
sum = 0

while n>0:
    digit = n%10
    sum = (sum*10) + digit
    n = n // 10

if sum == original:
    print("Palindrome number...") 
else:
    print("Not Palindrome nummber...")

print(sum)