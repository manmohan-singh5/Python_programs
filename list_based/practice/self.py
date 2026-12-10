# 1]. WAP to find the first maximum number in the list.
"""
l1 = [1,2,3,14,5,6,7,8,9]
# print(max(l1))
max_ele = l1[0]

for i in l1:
    if max_ele < i:
        max_ele = i
print(max_ele)

"""
# 2]. WAP to find the first minimum number in the list.
"""
l1 = [1,-2,3,-14,5,6,7,8,9]
# print(min(l1))

min_ele = l1[0]

for i in l1:
    if min_ele > i:
        min_ele = i
print(min_ele)

"""

# 3] WAP to find the first two maximum elements from the list
"""
l1 = [1,-2,3,-14,15,6,7,8,9]
max_1 = l1[0]
max_2 = l1[1]

for i in l1:
    if i > max_1:
        max_2 = max_1
        max_1 = i
    elif i > max_2:
            max_2 = i

print(max_1, max_2)

"""
# 4] WAP to display the missing elements from the list excluding the list.

l1 = [8,21,33,49,56,65,77]


