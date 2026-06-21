def rev(lst):
    if len(lst)<1:
        return lst
    return rev(lst[1:])+[lst[0]]
lst=[1,2,3,4,5]
print(rev(lst))