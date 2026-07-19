print('|This code is for a simple calculator that can perform addition, subtraction, multiplication, and division|')
print('\t Welcome to the simple calculator')
a=float(input('please enter the first number:'))
b=float(input('please enter the Second number:'))
mathOperations=input('Give the operation you want:')
def add(a, b):
    print('\t |Sum of the Number| \n first number',a,'+ ,Second number',b,'\n Result is', a+b)
def subtract(a, b):
    print('\t |Subtraction of the Number| \n first number',a,'- ,Second number',b,'\n Result is',a-b)
def multiply(a, b):
    print('\t |Multiplication of the Number|,\n ,first number',a,'x,Second number',b,'\n Result is',a*b)
def divide(a, b):
    if b != 0:
        print('\t |Divison of the Number|,\n  first number',a,'/,Second number',b,'\n Result is',a/b)
    elif b==0:
        print('Math error: it will give you infinity')
def remainder(a, b):
    if b!=0:
        print('\t |Remainder of the Number| ,\n first number',a,'% ,Second number',b,'\n Result is',a%b)
    elif b==0:
        print('Math error: it will give you infinity')
if mathOperations=='+':
    result=add(a,b)
elif mathOperations=='-':
    result=subtract(a,b)
elif mathOperations=='*':
    result=multiply(a,b)
elif mathOperations=='/':    
    result=divide(a,b)
elif mathOperations=='%':
    result=remainder(a,b)
