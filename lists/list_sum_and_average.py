x=[7,8,9,0,4,43,45]
t=x[0]
for i in range(1,len(x)):
    sum=t+x[i]
print('sum of length elements', sum)
print('average' , sum/len(x))