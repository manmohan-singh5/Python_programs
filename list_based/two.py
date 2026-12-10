# 1]. 
"""
n = int(input("Enter total size: "))

res = []
for i in range(n):
    val = int(input("Enter the value: "))
    res += [val]
print(res)

"""
# 2].
"""
n = int(input("Enter total size: "))

res = []
for i in range(n):
    val = input("Enter the value: ")
    try:
        res.append(int(val))
    except:
        try:
            res.append(float(val))
        except:
            try:
                res.append(complex(val))
            except:
                res.append(val)

print(res)

"""

# 3]. find the sum of list elements.
"""
l1 = [1,2,3,4,5]
sum = 0
for i in l1:
    sum = sum + i
print(l1,"Sum is: ",sum)

"""
# 4]. if list elements is heterogenious so how can I sum of all integers.

"""
l1 = [11, 3, 10.56, 'rahul', 30, 'tiger', 11, 45+6j, 10]
sum = 0
for i in l1:
    if type(i) == int:
        sum = sum + i
    # elif type(i) == float:
    #     sum = sum + i
    # elif type(i) == complex:
    #     sum = sum + i
print(l1,"Sum is: ",sum)

"""
# same program another approach.
"""
l1 = [11, 3, 10.56, 'rahul', 30, 'tiger', 11, 45+6j, 10]
sum = 0
for i in l1:
    if isinstance(i,(int,float,complex)): # sum of (int,float,complex) elements.
        sum = sum + i
print(sum)

"""
# 5]. find the count of even and odd occurence elements in a given list along with its sum.
#so need to take total size of a list and accept only the integer elements.(for both homogenious and heterogenious elements)
"""
l1 = l1 = [11, 3, 10.56, 'rahul', 30, 'tiger', 11, 45+6j, 10]
even = 0
cnt_even = 0
odd = 0
cnt_odd = 0

for i in l1:
    if type(i) == int:
        if i%2==0:
            cnt_even += 1
            even = even + i
        else:
            cnt_odd += 1
            odd = odd + i

print(l1,"\n")
print("sum of even elements: ",even,"\t\t Total Even elements: ",cnt_even)
print("\nsum of odd elements: ",odd,"\t\t Total Odd elements: ",cnt_odd)

"""
# 6]. WAP to move the zero's to the last and all the one's first.

# input ==> l1 = [1,1,0,0,1,1,1,0,1,0,1,1,0,1,1,0,1,0,1]
# output ==> l1 = [1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0,0,0,0]


# taking empty list.
"""
l1 = [1,1,0,0,1,1,1,0,1,0,1,1,0,1,1,0,1,0,1]
l2 = []
l3 = []
for i in l1:
    if i == 1:
        l2 += [i]
    else:
        l3 += [i]
print(l2 + l3)

"""
# without taking empty list.
"""
l1 = [1,1,0,0,1,1,1,0,1,0,1,1,0,1,1,0,1,0,1]
print(l1)

one_count = 0
for i in l1:
    if i == 1:
        one_count += 1
print("count of one in list: ",one_count) 

for i in range(len(l1)):
    if i < one_count:
        l1[i] = 1
    else:
        l1[i] = 0
print(l1)

"""

# 7]. check the list is palindrome or not.

# input ==> l1 = [1,2,3,4,3,2,1]
# output ==> l1 = [1,2,3,4,3,2,1]
"""
l1 = [1,2,3,4,3,2,1]

l2 = l1[::-1]
print(l2)
print("Palindrome" if l1==l2 else "Not Palindrome")

"""

# another approach

l1 = [1,2,3,4,3,2,1]

j = len(l1)-1
for i in range(len(l1)):
    if l1[i] != l1[j]:
        print("Not Pallindrome...")
        break
    j -= 1
else:
    print("Pallindrome...")




