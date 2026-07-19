#list: e.g(1,2,3,,4,5) single row, 5 column
N=int(input('enter number of elements to be stored in the list:'))
x=[]
for n in range(N):
    print('enter the ekement at index ', n , ':')
    e_list=int(input())

    x.append(e_list) # it shows that to store in x index position acoording to range

#index    0,1,2
#x =[x[0], x[1] ,x[2]]

for i in range(N):
    print(x[i], end='\t')