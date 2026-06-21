betty=[14,34,3,67,43]
for i in range(0,5):
    mini=i
    for j in range(i+1,5):
        if(betty[mini]>betty[j]):
         betty[j],betty[mini]=betty[mini],betty[j]
print(betty)

