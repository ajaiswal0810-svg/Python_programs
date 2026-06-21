betty=[14,34,3,67,43]
for i in range(5,-1,-1):
    for j in range(0,i-1):
        if(betty[j]>betty[j+1]):
         betty[j],betty[j+1]=betty[j+1],betty[j]
print(betty)














