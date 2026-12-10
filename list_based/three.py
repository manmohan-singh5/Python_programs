# 1]. WAP to display pairs of a given target value.
"""
l1 = [2,3,4,1,5,6,2,3,1,6,8,9,10,3,5,6,2,2,7,4,2]
target = 100

for i in range(len(l1)):
    for j in range(len(l1)):
        if l1[i] + l1[j] == target:
            print((l1[i],l1[j]))

"""
# 2]. WAP to display comman elements present in both the list.
"""
l1 = [2,3,7,1,5]
l2 = [8,3,6,9,5,8]

for i in l1:
    if i in l2:
        print(i,end=" ")
"""

# 3]. WAP to display duplicate elements present in a list.
"""
l1 = [2,3,4,1,5,2,5,5,1,2,3,10,7,8,9,2,1]

d1 = {}

for i in l1:
    if i not in d1:
        d1[i] = 1
    else:
        d1[i] += 1
#print(d1)

for i in d1:
    if d1[i] > 1:
        print(i,end=" ")
        
"""
# using inbuilt function
"""
l1 = [2,3,4,1,5,2,5,5,1,2,3,10,7,8,9,2,1]
res = []
for i in l1:
    if l1.count(i) > 1:
        if i not in res:
            res.append(i)
print(res)

"""

# 4]. WAP to display the first and last index of a given target value.
"""
l1 = [1,2,1,1,3,4,6,11,4,11,56,23,7,11,7,8,2,1,45]

target = 11 # (7,13)
idx1 = 0
idx2 = 0

for i in range(len(l1)):
    if l1[i] == target:
        idx1 = i
        # print(i,end=" ")
        break
for i in range(len(l1)-1,-1,-1):
    if l1[i] == target:
        idx2 = i
        break
print(idx1,idx2)
    
"""

# same program using function
"""
def first_last(l1,target):
    idx1 = 0  
    idx2 = 0
    # idx1 = -1
    # idx2 = -1

    for i in range(len(l1)):
        if l1[i] == target:
            idx1 = i
            break
    
    for i in range(len(l1)-1,-1,-1):
        if l1[i] == target:
            idx2 = i
            break
    
    return idx1,idx2


l1 = [1,2,1,1,3,4,6,11,4,11,56,23,7,11,7,8,2,1,45]
target = 11 # (7,13)
# res = first_last(l1,target)
# print(res)
print(first_last(l1,target))

target = 6 # (6,6)
print(first_last(l1,target))

target = 12  # (-1,-1)
print(first_last(l1,target))
"""
# same program using single for loop
"""
def first_last(l1,target):
    idx1 = -1
    idx2 = -1

    for i in range(len(l1)):
        if l1[i] == target:
            if idx1 == -1:
                idx1 = i
            idx2 = i
    
    return idx1,idx2


l1 = [1,2,1,1,3,4,6,11,4,11,56,23,7,11,7,8,2,1,45]

target = 11 # (7,13)
print(first_last(l1,target))

target = 6 # (6,6)
print(first_last(l1,target))

target = 12  # (-1,-1)
print(first_last(l1,target))

"""

# 6]. WAP to find the product of all the elements in a list excluding the number in each iteration.(assignment)

l1 = [2,5,4,3,6]  # [360, 144, 180, 240, 120]
i = l1[0]
j = l1[1]
l2 = []
product = 1

for i in l1:
    for j in l1:
        l1[product] = product * l1[j]

    l2.append(product)
print(l2)










































