#Method 1
x = 9

i = 1
k=0
while x < 10:
    print(i)
    for j in range(15000000): #this loop is use for delay
        k=k+1
    if i==10:
        break

    i = i + 1         #Accumulation


# another method to apply accumalation

x=1
for i in range(10):
    # x=x+2
    # print(x)

#equvilant way to do above things
    x =+2
print(x)

