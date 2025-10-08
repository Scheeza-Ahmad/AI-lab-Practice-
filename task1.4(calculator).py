def calculator(num1,num2,operator):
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

n1=float(input('Enter the first number : '))
n2=float(input('Enter the second number : '))
oper=input('Enter the operator (+,-,*,/): ')
calculator(n1,n2,oper)