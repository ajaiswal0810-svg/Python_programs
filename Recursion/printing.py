def yolo(name,n):
    if n<=0:
        return 0
    print(name)
    yolo(name,n-1)

yolo("Aditi",10)