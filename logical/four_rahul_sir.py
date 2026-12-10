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
"""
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

"""

# WAP to find the frequency of each number from the given number.
# my way but wrong approach
"""
n = int(input("n: "))
temp = n

while n>0:
    count = 0
    
    for i in range(1,9+1):
        digit = n%10
        n = n//10
        if digit==i:
            count +=1
        print(digit," ==> ",count)
    print()

"""
# by sir using dictionary.
"""
n = int(input("n: "))
d1 = {}

while n!=0:
    rem = n % 10
    if rem not in d1:
        d1[rem] = 1
    else:
        d1[rem] += 1
    n = n//10

for k,v in d1.items():
    print(k,"==>",v) 

"""
# using list.
"""
l1 = [0] * 10
print(l1,"\n\n",type(l1))

"""
# WAP to convert a given number to its binary formate.
"""
n = int(input("n: "))
bi = 0
temp = 1

while n!=0:
    rem = n % 2
    bi = bi + temp * rem
    temp = temp * 10
    n = n // 2

print(bi)

"""























