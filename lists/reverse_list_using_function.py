def Reverse(z):
    u=len(z)
    for p in range(u//2):
            non=z[p]
            z[p]=z[u-(p+1)]
            z[u-(p+1)]=non
    return z
x=int(input('Enter the no. of values you want to put:'))
z=[]
for i in range(x):
    print('enter the value at index ',i,':',end='')
    y=int(input())
    z.append(y)
print(z)
Reversed_list=Reverse(z)
print(Reversed_list)