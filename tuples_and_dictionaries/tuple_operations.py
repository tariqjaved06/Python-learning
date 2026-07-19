#Like list there is another type of data storage "tupple"
# tupple is used to store constant
# once it is store than cannot change
# most of the list method is not avaliable except index  
x=[4,1,0,19,8]
y=(3,9,6,1,6)
z=y+(x,)  # append method in tupple and comma is a part of syntax during this that list added in it consider as a list

for i in range(len(x)): #this method is used to append the every element of x as singular elements of y
	y=y+(x[i],)  # append method in tupple and comma is a part of syntax during this that list added in it consider as a list

count=y.count(6)#how many times any number stored
print(count)


ind=y.index(6) # first this number first time lie  y[2]=0 this is wrong you cannot change the value of tupple

print(ind)
print(y)
print (z)

