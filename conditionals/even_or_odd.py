#conditional statement(using of if is an conditional statement)
#this method is mostly use for rational operator
#if we not put the type of input so it is automatically consider as string type 
#computer use there time for process
#time depends on  frequency we calculate by f is inversely proportionl to the t
#core means there is no of process in a single process. more core has more speedly work done
# if you put non useful instructions than it becomes slow the whole system
# always use only useful instructions 
# if one statement is true than check other statement is not compulsory( due this progarm work more speedly)
# elif is use like a as if / otherwise
print('program to check if value of x is even or odd')

for i in range(100):

    x=int(input('enter the value of x:' )) 
    #== is use to check any thing
    if x % 2 == 0:
        print('x contains an even number')
    #!= shows not equal to 
    elif x % 2 ==1:
        print('x contains an odd number')
    print('do you want to continnue using the  program (y/n):' , end='')   
    r=(input())     
    if r == 'n':
        break