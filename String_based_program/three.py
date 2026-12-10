# Q.1] WAP to check the given string can become a mirror string or not.
"""
val = input("Enter any string: ")
flag = False

for i in val:
    if i not in ('A','H','I','M','O','T','U','V','W','X','Y'):
        flag = True

if True:
    print(f"{val}: string is mirror")
else:
    print(f"{val}: string is not mirror")


"""
# using sir logic
"""
def is_mirror_string(s1):
    mirror_chars = {'A','H','I','M','O','T','U','V','W','X','Y','o','v','w','x','8'}

    for i in s1:
        if i not in mirror_chars:
            return False
    return True

#s1 = "MADAM"
#s1 = "AMMA"
s1 = 'WOW'
if is_mirror_string(s1):
    print("Mirror")
else:
    print("Not Mirror")

"""

# Q.2] WAP to string divisior.
"""
import math

s1 = "A boy purchased a bullet to take his girlfriend for long ride he unable to hear her voice because of loud bullet sound so he sold his bullet and purchased a scooty one year later they got married again he sold his scooty and purchased a bullet again"

s2 = ""

for i in s1:
    if i == " ":
        continue
    else:
        s2 += i

print(s2)
print("s1 length: ",len(s1))
print("s2 length: ",len(s2))

print()
res = round(math.sqrt(len(s2)))
# print(res)
# print()
# for i in range(0,len(s2),res):
#     print(s2[i:res])

s3 = ""
cnt = 0

for i in s2:
    if cnt == res:
        s3 += "\n"
        cnt = 0
    s3 += i
    cnt += 1
print(s3)


"""

# Q.3] WAP to check the every word present which location in the given string.
"""
s1 = "If you always do what you always did you will always get what you always got"

res = s1.split()
dict = {}

for i in range(len(res)):
    if res[i] not in dict:
        dict[res[i]] = [i]
    else:
        dict[res[i]] += [i]

print(dict)

"""

# Q.4] WAP to check the given string can become a strong password or not.

# ==> it length should be minimum 8-charactor and maximum up to 30-charactor.
# ==> it should contain atleast one special charactor, one numeric charactor, one lower case and one upper case charactor.

s1 = "Mypassword@123"
print(s1)
























