#list comprehension
x=[]
N=int(input('please enter number of elements in list to store in list'))
                        # for example N=4
for i in range(N):  # we use N in range because you want to ilerate the loop according to input  i=10,11,12,13 # we can uselist instead of range 
    print('Enter the value at index ', i )                         # we donot care about values but we care about no of values
    a=float(input())
    x.append(a)

#x=[3,9,0,1]    N=4
#  0 1 2 3

# y = [6,18,0,2]
#METHOD 1
        # y=[]
        # for i in range(N):
        #     y.append(x[i]*2)
        # print(y)

#METHOD 2 (list comprehenssion:replacement of above three lines)
y=[x[i]*3 for i in range (N) ]
print(y)


# z=[y[i] for i in range (N) if y[i]%2==0]
# print(z)

z=[y[i] for i in range (N) if i%2==0]
print(z)
