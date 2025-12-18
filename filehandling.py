file=open('demo.txt','r')
print(file.read())
file.close()

file=open('demo.txt','a')
print(file.write('sorry'))
file.close()

