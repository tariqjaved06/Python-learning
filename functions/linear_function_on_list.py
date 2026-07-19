#Write a Python program that takes N integers into a list x, applies the linear function y = 2x + 4 to each element, stores the results in a new list y, and prints the resulting list.
N=int(input('please enter the value of elements to be stored in the list:'))
x=[]
for i in range(N):  #x=[9,2,3,4]
   a=int(input())  
x.append(a)
                  #i= 0 1 2 3
                      #x[0] , x[1] , x[2] ,x[3] # after every input the value of a replace with new value 
y=[] #y[0]=m*x+c                #y=[(3*x[0]+4),(3*x[1]+4), (3*x[2]+4), (3*x[3]+4)]
m=2
c=4
for i in range(N):
    a=m*x[i]+c  # after every input the value of a replace with new value 
    y.append(a)
print(y)