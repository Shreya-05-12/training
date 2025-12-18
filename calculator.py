a=int(input("enter first num: "))
b=int(input("Enter the second number: "))
operator=input("Enter the operator(+,-,*,/): ")
if operator=='+':
    print(a+b)
elif operator=='-':
    print(a-b)
elif operator=='*':
    print(a*b)
else:
    print(a/b)
