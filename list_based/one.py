# 1]. WAP to find the first maximum number in the list.
# using iterate the items.
"""
l1 = [1,2,3,4,5,6,7,8,9]
max_ele = l1[0]
for i in l1:
    if i > max_ele:
        max_ele = i

print(l1," ==> Maximum Element is: ",max_ele)

"""
# using range() with the iterate of indexing.
"""
l1 = [11,24,2,5,98,3,6,5,11]
max_ele = l1[0]
idx = 0

for i in range(len(l1)):
    if l1[i] > max_ele:
        max_ele = l1[i]
        idx = i

print(l1," ==> Maximum Element is: ",max_ele)
print("Present the location of: ",idx)

"""

# 2]. WAP to find the first minimum number in the list.
"""
l1 = [11,24,2,5,98,3,6,5,11]
min_ele = l1[0]
idx = 0

for i in range(len(l1)):
    if l1[i] < min_ele:
        min_ele = l1[i]
        idx = i

print(l1," ==> Minimum Element is: ",min_ele)
print("Present the location of: ",idx)

"""

# 3] WAP to find the first two maximum elements from the list
"""
l1 = [11,24,2,5,98,3,6,5,11]
max_1 = l1[0]
max_2 = l1[1]
idx_1 = 0
idx_2 = 1

for i in range(len(l1)):
    if l1[i] > max_1:
        max_2 = max_1
        max_1 = l1[i]
        idx_2= idx_1
        idx_1 = i
    elif l1[i] > max_2:
        max_2 = l1[i]
        idx_2 = i


print(l1," ==> First Maximum Element is: ",max_1)
print("Present the location of: ",idx_1)
print()
print(l1," ==> Second Maximum Element is: ",max_2)
print("Present the location of: ",idx_2)

"""

# Using iterate the items.
"""
l1 = [11,24,2,5,98,3,6,5,11]
max_1 = l1[0]
max_2 = l1[1]
idx_1 = 0
idx_2 = 1

for i in l1:
    if i > max_1:
        max_2 = max_1
        max_1 = i
    elif i > max_2:
        max_2 = i

print(l1," ==> First max: ",max_1)
print(l1," ==> Second max: ",max_2)

"""

# 4] WAP to display the missing elements from the list excluding the list.
"""
l1 = [8,21,33,49,56,65,77]

for i in range(len(l1)-1):
    # first = l1[i]
    # second = l1[i+1]

    # for j in range(first+1,second):
    #     print(j,end=" ")

    for j in range(l1[i]+1,l1[i+1]):
        print(j,end=" ")

"""
# 5] WAP to find the reverse the given list.
# without using for loop and silicing.

l1 = [2,3,1,5,6,7]

# l1.reverse()
# print(l1)

# l1 = l1[::-1]
# print(l1)

# print(l1)
# res = []
# for i in range(len(l1)-1,-1,-1):
#     res.append(l1[i])
# print(res)

# with the help of while loop and swaping.

print("l1 Before: ",l1)
i = 0
j = len(l1)-1
while i < j:
    l1[i],l1[j] = l1[j],l1[i]
    i += 1
    j -= 1

print("l1 After: ",l1)

    