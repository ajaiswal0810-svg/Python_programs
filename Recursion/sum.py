def sum(n,add=0):
    if n<=0:
        return 0
    return n+sum(n-1)
print(sum(3))

