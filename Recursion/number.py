def asc(n,c=1):
    if c>n:
        return
    print(c)
    asc(n,c=c+1)
asc(10)

def dsc(a):
    if a<=0:
        return
    print(a)
    dsc(a-1)
dsc(10)