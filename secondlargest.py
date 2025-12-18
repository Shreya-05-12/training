a=int(input("enter the first num: "))
b=int(input("enter the second num: "))
c=int(input("enter the third num: "))
if (a>b and a<c) or (a>c and a<b):
    print("a is second largest")
elif (b>c and b<a) or (b>a and b<c):
    print("{b} is second largest")
else:
    print("c")