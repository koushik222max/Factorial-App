def fact(n):
    if n==1:
        return 1

    else:
        return n*fact(n-1)
a=int(input('Enter the value to get factorials:'))   #USED RECURSSIVE FUNCTION
print(f'The factorial of{a} is:',fact(a))


#MATHEMATICAL PROCESS TO FIND THE FACTORIAL OF THE NUMBER

''' f(n)=nx(n-1)x(n-2)_____x1
    f(n-1)=n-2*n-3*_____x1

    ex:-f(4)=4x3x2x1 or 4xf(3)'''


