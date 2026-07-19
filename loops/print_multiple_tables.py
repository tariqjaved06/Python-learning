#method no.1 but this is not a valuable method
l=1
for y in range(1,11):
    print (l , "x" , y , "=" ,l*y , "\t" , 
           l+1 , "x" , y , "=" ,(l+1)*y , "\t",
           l+2 , "x" , y , "=" ,(l+2)*y , "\t",
           l+3 , "x" , y , "=" ,(l+3)*y , "\t",
           l+4, "x" , y , "=" ,(l+4)*y )

# method no.2 (nested loop method)
print("the following program will print tables till n " , "\n\n")
n=int(input("the value of n: "))

for n in range(1,n+1):
    print("**************************")
    print("Table of", n )
    print("**************************")

    for y in range(1,11):

        print ( n , "x" , y , "=" ,n*y, "\t" )
