
print('|This program is use for finding the negative values along with their indices|')
print('\t','\t','\t','\t','----lets go----')
t=int(input('enter the number of elements:'))
y=[]
for i in range(t):
    print('enter the value at index', i)
    print('\t','\t','\t','\t', '*******************')
    z=int(input())
    y.append(z)
negative_list=[]
indices_of_negative_list=[]
for i in range(t):
    if y[i]<0:
        negative_list.append(y[i])
        indices_of_negative_list.append(i)
print('negative list found',negative_list, '\n' ,'\t', 'at indices' , indices_of_negative_list)

