print('|This code is use for getting real numbers|')
x=int(input('enter the number of values stored in a list:'))
t=[]
for i in range (x):
    print('\t','\t','\t','\t','************')
    print('enter the value at index' , i )
    a=float(input())
    t.append(a)
for u in range(x):
    if t[u]/int(t[u])==1:
        t.append(int(t[u]))
print('The list of Real numbers is:',t[u])

#Method 2
print('|This code is use for getting real numbers|')
x=int(input('enter the number of values stored in a list:'))
t=[]
for i in range (x):
    print('\t','\t','\t','\t','************')
    print('enter the value at index' , i )
    a=float(input())
    t.append(a)
o=[t[z] for z in range(x) if t[z]/int(t[z])==1]
t=o
print('The list of Real numbers is:',t)