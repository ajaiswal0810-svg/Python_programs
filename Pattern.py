# * * * * * 
# * * * * * 
# * * * * * 
# * * * * * 
# * * * * * 

for i in range(1,6):
    for j in range(1,6):
        print("*",end=" ")
    print()


# * 
# * * 
# * * * 
# * * * * 
# * * * * * 

for i in range(1,6):
    for j in range(0,i):
        print("*",end=" ")
    print()


# 1 
# 1 2 
# 1 2 3 
# 1 2 3 4 
# 1 2 3 4 5 

for i in range(1,6):
    for j in range(1,i+1):
        print(j,end=" ")
    print()


# 1 
# 2 2 
# 3 3 3 
# 4 4 4 4 
# 5 5 5 5 5 

for i in range(1,6):
    for j in range(1,i+1):
        print(i,end=" ")
    print()


# * * * * * 
# * * * * 
# * * * 
# * * 
# * 

for i in range(6,0,-1):
    for j in range(1,i):
        print("*",end=" ")
    print()


# 1 2 3 4 5 
# 1 2 3 4 
# 1 2 3 
# 1 2 
# 1 

for i in range(6,0,-1):
    for j in range(1,i):
        print(j,end=" ")
    print()


#         *         
#       * * *       
#     * * * * *     
#   * * * * * * *   
# * * * * * * * * * 

for i in range(1,6):
    for j in range(5,0,-1):
        if(j==i or j<i):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    
    for k in range(2,6):
        if(k<i or k==i):
            print("*",end=" ")
        else:
            print(" ",end=" ")    
    print()


# * * * * * * * * *   
#   * * * * * * *     
#     * * * * *       
#       * * *         
#         *     

for i in range(1,6):
    for j in range(1,6):
        if(j>i or i==j):
            print("*",end=" ")
        else:
            print(" ",end=" ")  
    
    for k in range(5,0,-1):
        if(k<i or k==i):
            print(" ",end=" ")
        else:
            print("*",end=" ")     
    print()


#         *         
#       * * *       
#     * * * * *     
#   * * * * * * *   
# * * * * * * * * * 
# * * * * * * * * *   
#   * * * * * * *     
#     * * * * *       
#       * * *         
#         *      

for i in range(1,6):
    for j in range(5,0,-1):
        if(j==i or j<i):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    
    for k in range(2,6):
        if(k<i or k==i):
            print("*",end=" ")
        else:
            print(" ",end=" ")    
    print()
for i in range(1,6):
    for j in range(1,6):
        if(j>i or i==j):
            print("*",end=" ")
        else:
            print(" ",end=" ")  
    
    for k in range(5,0,-1):
        if(k<i or k==i):
            print(" ",end=" ")
        else:
            print("*",end=" ")     
    print()


# * 
# * * 
# * * * 
# * * * * 
# * * * * * 
# * * * * 
# * * * 
# * * 
# * 

for i in range(1,6):
    for j in range(0,i):
        print("*",end=" ")
    print()
for i in range(5,0,-1):
    for j in range(1,i):    
        print("*",end=" ")
    print()


# 1 
# 0 1 
# 1 0 1 
# 0 1 0 1 
# 1 0 1 0 1 

for i in range(1,6):
    for j in range(0,i):
        if((i-j)%2==0):
            print(0,end=" ")
        else:
            print(1,end=" ")
    print()


# 1             1 
# 1 2         2 1 
# 1 2 3     3 2 1 
# 1 2 3 4 4 3 2 1 

for i in range(1, 5):
    for j in range(1, i + 1):
        print(j, end=" ")

    for s in range((4 - i) * 4):
        print(" ", end="")

    for k in range(i, 0, -1):
        print(k, end=" ")

    print()


# 1 
# 2 3 
# 4 5 6 
# 7 8 9 10 
# 11 12 13 14 15 

a=1
for i in range(1, 6):
    for j in range(1, i + 1):
       print(a,end=" ")
       a=a+1
    print()


# A 
# A B 
# A B C 
# A B C D 
# A B C D E 

alpha="ABCDE"
for i in range(1, 6):
    for j in range(0,i):
       print(alpha[j],end=" ")
    print()


# A B C D E 
# A B C D 
# A B C 
# A B 
# A 

alpha="ABCDE"
for i in range(5,0,-1):
    for j in range(0,i):
       print(alpha[j],end=" ")
    print()


# A 
# B B 
# C C C 
# D D D D 
# E E E E E 

alpha="ABCDE"
for i in range(0, 5):
    for j in range(0,i+1):
       print(alpha[i],end=" ")
    print()









  


