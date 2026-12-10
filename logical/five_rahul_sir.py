# WAP to check the given number is a evil number or odious number or not.
"""
n = int(input("n: "))
bi = 0
temp = 1
count = 0

while n!=0:
    rem = n%2
    if rem == 1:
        count += 1
    bi = bi + temp * rem
    temp = temp * 10
    n = n // 2



print(bi)
print(count)

# print("Evil number" if count%2 == 0 else "Odious number")

"""
# WAP to check the given number is disairum number or not.

# using len()
"""
n = int(input("n: "))
original = n
length = len(str(n))
sum = 0

while n>0:
    rem = n % 10
    sum = sum + (rem ** length)
    n = n//10
    length -= 1

if original == sum:
    print(original," IS a Disairum number...")
else:
    print(original," Not a Disairum number...")    

"""
# without using len()
"""
n = int(input("n: "))
original = n
n2 = n

# count the digit of the number
count = 0
while n2 != 0:
    count += 1
    n2 = n2 // 10

print("length of number: ",count)

# main logic to check Disairum number or not
sum = 0
while n>0:
    rem = n % 10
    sum = sum + (rem ** count)
    n = n//10
    count -= 1

if original == sum:
    print(original," IS a Disairum number...")
else:
    print(original," Not a Disairum number...")    

"""
# WAP to find the super digit of a given number.
"""
n = int(input("n: "))
temp = n
n2 = n
sum = 0

while n >= 10:
    temp = n
    res = 0
    while temp != 0:
        res = res + (temp % 10)
        temp = temp // 10
    n = res

print("Super digit of given number is: ",n)

"""
# WAP to check a given number is happy number or not.
# it is a number if finally reaches 1, when the number is replaces with the sum if the square of it digits.

# n = 19
# 1**2 + 9**2 ==> 1 + 81 ==> 82
# 8**2 + 2**2 ==> 64 + 4 ==> 68
# 6**2 + 8**2 ==> 36 + 64 ==> 100
# 1**2 + 0**2 + 0**2 ==> 1 + 0  + 0 ==> 1
"""
n = int(input("n: "))
temp = n
sum = 0

while n >= 10:
    temp = n
    res = 0
    while temp != 0:
        res = res + ((temp % 10) ** 2)
        temp = temp // 10
    n = res

# print("n: ",n)
# print("res",res)

if n==1:
    print("Happy number...")
else:
    print("Not happy nomber...")

    """

# WAP to check a

n = 2393415
e_sum = 0
o_sum = 0

while n != 0:
    rem = n % 10
    if rem % 2 == 0:
        e_sum += ord(str(rem))
    else:
        o_sum += ord(str(rem))

    n = n // 10

if e_sum > o_sum:
    print("Even is greater...")
else:
    print("Odd is greater...")















