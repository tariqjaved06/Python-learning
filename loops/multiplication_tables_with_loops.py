#loop 

x = int(input("please enter the valueof x:"))

print("x*1" , "=" , x*1)
print(x , "x 1" , "=" , x*1)
print(x , "x 2" , "=" , x*2)
print(x , "x 3" , "=" , x*3)
print(x , "x 4" , "=" , x*4)


l=int(input("the value of l: "))
for t in range(1,11):
    print (l , "x" , t , "=" ,l*t)
m=l+1
for t in range(1,11):
    print (m , "x" ,t, "=", m*t)
n=m+1
for t in range(1,11):
    print (n , "x" ,t, "=", n*t)
o=n+1
for t in range(1,11):
    print (o, "x" ,t, "=", o*t)
p=o+1
for t in range(1,11):
    print (p, "x" ,t, "=", p*t)
