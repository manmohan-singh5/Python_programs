# 1]. Find sum of all elements in a list.
"""
l1 = [1,2,3,4,5,6,7,8,9]
sum = 0
for i in l1:
    sum = sum + i

print(l1,"Sum of all elements in the list==> ",sum)

"""
#using sum() function
"""
l1 = [1,2,3,4,5,6,7,8,9]
print(sum(l1))

"""

# 2]. Find maximum and minimum element
"""
l1 = [3,6,4,8,22,9,2,1]
max = l1[0]

for i in l1:
    if i > max:
        max = i

print(l1,"Maximum element is: ",max)

"""
# using max() function
"""
l1 = [3,6,4,8,22,9,2,1]
print(max(l1))

"""

# 3]. Reverse a list (without using built-in)
"""
l1 = [1,2,3,4,5,6,7,8,9]

i = len(l1)-1
while i>=0:
    print(l1[i],end=',')
    i -= 1

"""
# same program another way.
"""
l1 = [1,2,3,4,5,6,7,8,9]

print("list Before: ",l1)

i = 0
j = len(l1)-1
while i < j:
    l1[i],l1[j] = l1[j],l1[i]
    i += 1
    j -= 1
print("list After: ",l1)

"""
# 4]. Count occurrences of an element

l1 = [2,4,3,1,2,5,3,5,4,6,7,7]

item = l1[5]
count = 0

for i in l1:
    if item == i:
        count += 1
print(item,"occurences: ",count)















