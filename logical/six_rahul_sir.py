# WAP to check the given number is automorphic number or not.
"""
# this logic works on the single digit number.
n = int(input("n: "))
squre = n*n

while squre>0:

    digit = squre % 10
    if n==digit:
        print("Number is automorphic...")
        break
    else:
        print("Not automorphic number...")
        break
    
"""

# this logic works on the multiple digit number.

"""n = int(input("n: "))
squre = n*n
print(squre)
temp = 10

while squre>0:

    digit = squre % temp
    if n==digit:
        print("Number is automorphic...")
        break
    else:
        print("Not automorphic number...")
        break
    temp = temp * 10
    squre //= 10

"""

# same program by sir logic
"""
n = int(input("n: "))
sq = n*n
print(sq)
temp = 10
flag = False

while sq != 0:

    rem = sq % temp
    if rem==n:
        flag = True
        break
    temp = temp * 10
    # sq = sq // 10   # for two digit number.

if flag:
    print("Automorphic number...")
else:
    print("Not automorphic number...")

    """
# WAP to check given number is fashinating number or not.
# my logic list and using append()
"""
n = int(input("n: "))
n2 = n
l1 = [1,2,3,4,5,6,7,8,9]
l2 = []

count = 0
while n>0:
    count += 1
    n //= 10

print("length of number: ",count)

for i in range(1,count+1):
    num1 = n2 * i

    l2.append(num1)

print("l2",l2)

if l1 == l2:
    print("It is a Fashinating number...")
else:
    print("Not a Fashinating number...")

"""

# sir logic
"""
n = int(input("n: "))
n2 = n * 2
n3 = n * 3

res = str(n) + str(n2) + str(n3)
print(res)
flag = True

for i in res:
    if i not in '123456789':
        flag = False
        break

if flag:
    print("facinating number...")
else:
    print("Not facinating nummber...")
    
"""

# same program sir logic using list and without using any type conversion.
"""
n = int(input("n: "))
n2 = n * 2
n3 = n * 3
res = [0] * 10

#n
while n != 0:
    res[n % 10] += 1
    n = n // 10
print(res)

#n2
while n2 != 0:
    res[n2 % 10] += 1
    n2 = n2 // 10
print(res)

#n3
while n3 != 0:
    res[n3 % 10] += 1
    n3 = n3 // 10
print(res)

flag = True

for i in range(1,10):
    if res[i] != 1:
        flag = False
        break

if flag:
    print("Facinating...")
else:
    print("Not Facinating...")
    
"""

# WAP to enter any number and print the first odd and then even numbers.