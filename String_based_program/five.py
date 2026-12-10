# Q.1] WAP to display the longest word in a given string.
"""
s1 = "every technical student need to attend the programming round in interview"
long = ""

for i in s1.split():
    if len(i) > len(long):
        long = i
print(long)

"""
# Q.2] WAP to display the shortest word in a given string.
"""
s1 = "every technical student need to attend the programming round in interview"

long = ""

for i in s1.split():
    if len(i) < len(long):
        long = i
print(long)

"""

# Q.3] WAP to encode the given string.( this logic works for only aaabbcddeef not for aaabbbccdddeffgaaabb)
"""
s1 = "aaaabbccccccddddeeeeeeeeffg"

s2 = ""

for i in s1:
    if i not in s2:
        s2 += i + str(s1.count(i))

print(s2)

"""

# Q.4] # Q.3] WAP to decode the given string. (this logic works only 1 digit number not for two digit)
"""
s1 = "a4b2c6d4e8f2g1"

s2 = ""

for i in range(len(s1)):
    if ord(s1[i]) >= 48 and ord(s1[i]) <= 57:
        s2 += s1[i-1] * int(s1[i])
print(s2) 

"""
# same program another way
"""
s1 = "a4b2c6d4e8f2g1"

s2 = ""

for i in range(len(s1)):
    if ord(s1[i]) >= 48 and ord(s1[i]) <= 57:
        s2 += s1[i-1] * (ord(s1[i]) - ord('0'))
print(s2) 

"""

# Q.5] WAP to display all possible sub string from the given string.

s1 = "ABCD"

for i in range(len(s1)):
    sub = ""
    for j in range(i,len(s1)):
        sub += s1[j]
        print(sub)



































































