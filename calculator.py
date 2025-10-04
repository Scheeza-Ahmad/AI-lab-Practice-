num1=float(input('Enter the first number : '))
num2=float(input('Enter the second number : '))
operator=input('Enter the operator (+,-,*,/): ')
if operator == '+':
    print('The sum of ',num1,' and ',num2,' is : ',num1+num2)
elif operator == '*':
    print('The product of ',num1,' and ',num2, ' is : ',num1*num2)
elif operator == '-':
    print('The difference of ',num1,' and ',num2,' is : ',num1-num2)
elif operator == '/':
    if num1 < 0 :
        print('The first number cannot be zero !!!')
    else:
        print('The remainder of ',num1,' and ',num2,' is : ',num1/num2)
else :
    print('Invalid operation Only operators like +,-,*,/ are valid!!')
    
    