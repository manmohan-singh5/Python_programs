#############################################################################################
#  21/05/2026

# 1] swap two value
"""
"""
#taking third variable
"""
c = b
b = a
a = c

print(f"After swap\na:{a}\tb:{b}")

"""
"""
c = a
a = b
b = c

print(f"After swap\na:{a}\tb:{b}")

"""

# addition and subtraction
"""
a = a+b
b = a-b
a = a-b

print(f"After swap\na:{a}\tb:{b}")

"""

#multiplication and divition  (but here facing zero division error)
"""
a = a*b
b = a//b
a = a//b

print(f"After swap\na:{a}\tb:{b}") 

"""
# but here also facing zero division error
"""
a = a*b
b = a/b
a = a/b

print(f"After swap\na:{int(a)}\tb:{int(b)}")

"""

# with the help of X-OR operator. (here not facing zero division error)
"""
a = a^b
b = a^b
a = a^b

print(f"After swap\na:{a}\tb:{b}") 

"""

# with the help of packing or unpacking 
"""
a,b = b,a

print(f"After swap\na:{a}\tb:{b}") 

"""

#####################################################################################
# 22/05/2026

# 2] swap three value
"""
a = int(input("a: "))
b = int(input("b: "))
c = int(input("c: "))

print(f"Before swap\na:{a}\tb:{b}\tc:{c}")

"""
#logic part
# using tuple (packing or unpacking)
# a,b,c = c,a,b

# using temprary veriable
"""
d = a
a = c
c = b
b = d

print(f"After swap\na:{a}\tb:{b}\tc:{c}")

"""

# using + or -
"""
a = a+b+c
b = a-b-c
c = a-b-c
a = a-b-c

print(f"After swap\na:{a}\tb:{b}\tc:{c}")

"""

# with the help of X-OR operator. (here not facing zero division error)
"""
a = a^b^c
b = a^b^c
c = a^b^c
a = a^b^c

print(f"After swap\na:{a}\tb:{b}\tc:{c}")
"""
#multiplication and divition  (but here facing zero division error)
"""
# not working

a = a*b*c
b = a//(b*c)
c = a//(b*c)
a = a//(b*c)
"""

"""
# its working

a = a*b*c
b = a//b//c
c = a//b//c
a = a//b//c

print(f"After swap\na:{a}\tb:{b}\tc:{c}")
"""



#####################################################################################
#3] WAP to check enter number is even or not
# logics
# value%2 == 0
# value%2 != 0
# value%2 > 0


"""
value = int(input("value: "))

if value%2 == 0: 
    print(f"value:{value} is even...")
else:
    print(f"value:{value} is odd...")

"""
#####################################################################################
#4] WAP to check enter number is even or not without using modulas (%).
# logics
# (value//2)*2 == value
# (value//2)*2 != value
# (value//2)*2 > value-1
"""
value = int(input("value: "))

if (value//2)*2 == value:
    print(f"value:{value} is even...")
else:
   print(f"value:{value} is odd...")

"""
#####################################################################################
#5] WAP to check enter number is even or not using bitwise operator.
# logics
# value & 1 == 0
# value & 1 != 0
# value & 1 == 1
# value | 1 == value + 1
# value | 1 == value
# (value >> 1) << 1 == value
# (value >> 1) << 1 == value - 1
"""
value = int(input("value: "))

print("\nusing bitwise AND operator\n")

if value & 1 == 0:
    print(f"value:{value} is even...")
else:
    print(f"value:{value} is odd...")

print("\nusing bitwise OR operator\n")

if value | 1 == value + 1:
    print(f"value:{value} is even...")
else:
   print(f"value:{value} is odd...")

print("\nusing bitwise left-right shift operator\n")

if (value >> 1) << 1 == value:
    print(f"value:{value} is even...")
else:
   print(f"value:{value} is odd...")
   
"""

# another way to check number is even or not
"""
res = ["even","odd"]
value = int(input("value: "))
print(f'{value} is {res[value%2]}')

"""









