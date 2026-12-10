# Q.1] WAP to insert as follow.
# ==> find the ascii value of each charactor and add a shift value given by user input and again convert into ascii value.
# ==> if the ascii value is even at the shift value , if the ascii value is odd then add half of the shift value.
"""
s1 = "rahulz" 
shift = 4

s2 = ""
for i in s1:

"""

# Q.2]. WAP to print the duplicate charactors from yhe given string.
# using dictionary.
#==================
"""
s1 = "manmohan singh"

d1 = {}

for i in s1:
    if i not in d1:
        d1[i] = 1
    else:
        d1[i] += 1
print(d1)
    
for i in d1:
    if d1[i] > 1:
        print(i,end=" ")

"""
# without using dictionary
#=========================
"""
s1 = "python programming"

for i in range(len(s1)):
    for j in range(i+1,len(s1)):
        if s1[i] == s1[j]:
            print(s1[i],end="")

"""

# Q.4] WAP to display the words which has a duplicate excluding duplicate.
"""
s1 = "python programming is Awesome , to understand practice reguraly from basics to advance"
# duplicate excludding means
# programming ==> programin
# Awesome ==> Awesom
# understand ==> understa
# reguraly ==> regualy
# basics ==> basic
# advance ==> advnce

s2 = s1.split()
# print(s2)
def duplicate(a):
    for i in a:
        if a.count(i) > 1:
            return True
    return False

for i in s2:
    if duplicate(i):
        s3 = []
        for k in i:
            if k not in s3:
                s3.append(k)
        print("".join(s3))      

"""
# by sir
"""
s1 = "python programming is Awesome , to understand practice reguraly from basics to advance"

res = ""
s2 = s1.split()
# print(s2)
def duplicate(a):
    for i in a:
        if a.count(i) > 1:
            return True
    return False

for i in s2:
    if duplicate(i):
        s3 = []
        for k in i:
            if k not in s3:
                s3.append(k)
        res += "".join(s3)   
    else:
        res += i + ""

print(res)

"""
# Q.5] WAP to count of vowels and consonants of each word in the form of list.

s1 = "The most violent man called one man the most violent"

# The ==> [1,2]
# most ==> [1,3]
# violent ==> [3,5]
# man ==> [1,2]
# called ==> [2,4]
# one ==> [2,1]
# the ==> [1,2]

d1 = {}

for i in s1.split():
    c,v = 0,0
    for j in i:
        if j in 'aeiouAEIOU':
            v += 1
        else:
            c += 1

    if i not in d1:
        d1[i] = [v,c]

print(d1)











