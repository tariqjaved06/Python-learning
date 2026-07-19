print('|This code is use for getting real numbers|')
x=int(input('enter the number of values stored in a list:'))
t=[]
for i in range (x):
    print('\t','\t','\t','\t','************')
    print('enter the value at index' , i )
    a=float(input())
    t.append(int(a))
print('The list of Real numbers is:',t)