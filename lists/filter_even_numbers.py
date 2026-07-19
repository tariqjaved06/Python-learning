# print('|This code is use for getting even numbers|')
x=int(input('enter the number of values stored in a list:'))
t=[]
for i in range (x):
    print('\t','\t','\t','\t','************')
    print('enter the value at index' , i )
    a=int(input())
    t.append(a)
o=[]
for u in range(x):
    if t[u]%2 == 0:
        t.append(t[u])
t=o        
print('The list of even number is:',t)

#Method 2
print('|This code is use for getting even numbers|')
x=int(input('enter the number of values stored in a list:'))
t=[]
for i in range (x):
    print('\t','\t','\t','\t','************')
    print('enter the value at index' , i )
    a=int(input())
    t.append(a)
t=[t[i] for i in range(x) if t[i]%2==0]
print('The list of even number is:',t)