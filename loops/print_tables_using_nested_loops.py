# method no.2 (nested loop method)
print("the following program will print tables till n " , "\n\n")
n=int(input("the value of n: "))

for  y in range(1,n+1) :
    # print("**************************")
    # print("Table of", n )
    # print("**************************")
    
    for n in range(1,11):
        print ( y , 'x' , n , '=' ,y*n , end='\t')
print()   
    

