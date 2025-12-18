name=input('enter your name: ')
roll=int(input("enter your roll  num: "))
m=int(input('enter maths marks: '))
p=int(input('enter physics marks: '))
e=int(input('enter english: '))
def total_marks(m,p,e):
    return m+p+e
    

def avg_marks(m,p,e):
    return (m+p+e)/3
    

def grade(avg):
    
    if avg>=90:
        return 'A'
    elif avg >= 80:
        return 'A'
    elif avg >= 70:
        return 'B'
    elif avg >= 60:
        return 'C'
    else:
        return 'F'
    
total=total_marks(m,p,e)
avg=avg_marks(m,p,e)
g=grade(avg)
print(total)
print(avg)
print(g)

