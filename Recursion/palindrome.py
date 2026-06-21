def palin(s):
    if len(s)<=1:
        return s
    return palin(s[1:])+s[0]

state="DID"
if state==palin(state):
    print("Yes")
else:
    print("No")