print('|This code is used to show which decimal number is largest|')
for delta in range(10000):
    first=float(input( 'enter first number is:'))
    print('*******')
    second=float(input( 'enter second number is:'))
    print('*******')
    third=float(input( 'enter third number is:'))
    print('*******')
    # The above statements Inputs three different floating points numbers from the user.
    if first>second and first>third:
        print ( 'first is a largest floating number' , '\n' , 'that number is' , first )   
        print (' ________________________________________________')
        # The above statement compare first number with the second and the third number
    elif second>first and second>third:  
        print( ' second is a largest floating number' ,'\n' , 'that number is', second )
        print (' ________________________________________________')
        # The above statement compare second number with the first and the third number
    elif third>first and third>second:
        print('third is a largest floating number', '\n' , 'that number is' , third )
        print (' ________________________________________________')
        # The above statement compare third number with the first and the second number
    print('do you want stop checking largest number (yep/nope);', end='')
    r=(input())
    if r == 'yep':
        break
    