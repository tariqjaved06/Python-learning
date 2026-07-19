N=int(input('please enter the value of elements to be stored in the list:'))
x=[]
for i in range(N):  #x=[9,3,0,1]
   a=int(input())  #i= 0 1 2 3   #x[0] , x[1] , x[2] ,x[3] # after every input the value of a replace with new value 
x.append(a)
for i in range(N-1): #i=0,1,2 # ascending order of x=[0,1,3,9]
   for j in range(i+1,N):
      if x[i] > x[j]:  #x[1]< x[0] then swap x[1] and x[0] values          
        temp=x[i] #temp=9   
        x[i]=x[j]  #x[0]=3  , x=[3,3,0,1]
        x[j]=temp
print(x)
print('the lowest is', x[0])
