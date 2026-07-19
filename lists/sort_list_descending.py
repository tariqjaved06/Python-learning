x=int(input('enter the number of values stored in a list:'))
t=[]
for i in range (x):
    print('enter the value at index' , i )
    a=int(input())
    t.append(a)
o=[]
for p in range(x):
    for z in range(1,x):
        if t[z-1] < t[z]:
            non_permanent= t[z-1]
            t[z-1] = t[z]
            t[z] = non_permanent
print(t)


# [4,2,6,9,4,6,4,]

