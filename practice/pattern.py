'''
Q.1]

only 5 X 5

* * * * *
*       *
*       *
*       *
* * * * *

'''
"""
row = int(input("row: "))
col = int(input("col: "))

for i in range(row):
    for j in range(col):
        if (i>0 and i<=3) and (j>0 and j<=3):
            print(" ",end=" ")
        else:
            print("*",end=" ")
    print()

"""

'''
Q.2]

only 5 X 5

* * * * *
*       *
*   @   *
*       *
* * * * *

'''
"""
row = int(input("row: "))
col = int(input("col: "))

for i in range(row):
    for j in range(col):
        if (i>0 and i<=3) and (j>0 and j<=3):
            if i==2 and j==2:
                print("@",end=" ")
            else:
                print(" ",end=" ")
        else:
            print("*",end=" ")
    print()

"""
'''
Q.3]

only 5 X 5

* 
* *   
*   *   
*     *  
* * * * *

'''
"""
n = int(input("n: "))

for i in range(n):
    for j in range(i+1):
        if (i==2 and j==1) or (i==3 and (j==1 or j==2)):
            print(" ",end=" ")
        else:
            print("*",end=" ")
    print()

"""
'''
Q.4]

      *
      *
  * * * * * 
      *
      *

'''
"""
n = int(input("n: "))

for i in range(n):
    for j in range(n):
        if ((i==0 or i==1) and (j==0 or j==1 or j==3 or j==4)) or ((i==3 or i==4) and (j==0 or j==1 or j==3 or j==4)):
            print(" ",end=" ")
        else:
            print("*",end=" ")
    print()

"""
# another approach ######################################       seen
"""
n = int(input("n: "))
row = n//2
col = n//2

for i in range(n):
    for j in range(n):
        if i==row or j==col:
            print("*",end=" ")
        else:
            print(" ",end="")
    print()

"""
'''
Q.5]

      *
      *
  * * @ * * 
      *
      *

'''
"""
n = int(input("n: "))

for i in range(n):
    for j in range(n):
        if ((i==0 or i==1) and (j==0 or j==1 or j==3 or j==4)) or ((i==3 or i==4) and (j==0 or j==1 or j==3 or j==4)):
            print(" ",end=" ")
        else:
            if i==2 and j==2:
                print("@",end=" ")
            else:
                print("*",end=" ")
    print()

"""

'''
Q.6]

* * * * *
* *   * *
*   *   *
* *   * *
* * * * *

'''
"""
row = int(input("row: "))
col = int(input("col: "))

for i in range(row):
    for j in range(col):
        if ((i==1 or i==3) and j==2) or (i==2 and (j==1 or j==3)):
            print(" ",end=" ")
        else:
            print("*",end=" ")
    print()
    
"""
'''
Q.7]


          1
        2 * 4
      * 6 * 8 * 
  10 * 12 * 14 * 16 
* 18 * 20 * 22 * 24 * 

'''
"""
n = int(input("n: "))
star = 1
val=1

for i in range(n):

    for j in range(n-1-i):
        print(" ",end=" ")

    for k in range(star):
        print("*",end=" ")

    print()
    
    star += 2
"""
'''
Q.8]

* * * * *
* *   * *
*   @   *
* *   * *
* * * * *

'''
"""
row = int(input("row: "))
col = int(input("col: "))

for i in range(row):
    for j in range(col):
        if ((i==1 or i==3) and j==2) or (i==2 and (j==1 or j==3)):
            print(" ",end=" ")
        else:
            if i==2 and j==2:
                print("@",end=" ")
            else:
                print("*",end=" ")
    print()

"""
'''
Q.9] this is last mock question...

s1 = 'PySpIdErS'
n = 5


        P * y * S
      * p * I *
    d * E * r
  * S * p *
Y * s * P

'''
n = int(input('n: '))
space = 4

for i in range(n):
    print(" " * (space),end=' ')

    for j in range(n):
        print("*",end=" ")

    print()
    space -= 1




'''
Q.10] this is last mock question...

n = 7

        *
      *   * 
     *     *  
    *       *
     *     *
      *   *
        * 


'''
