betty=[13,2,6,4]
for i in range(1,4):
    for j in range(i,0,-1):
        if(betty[j]<betty[j-1]):
            betty[j-1],betty[j]=betty[j],betty[j-1]
print(betty)