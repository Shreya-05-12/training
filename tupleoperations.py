colors=('blue','green','yellow','orange','red')
print(colors)
print(colors[1],colors[3])
print(len(colors))
#as tuples are immutable we can't change them,to change we convert tuple to list
colors=list(colors)
colors[0]='pink'
print(colors)