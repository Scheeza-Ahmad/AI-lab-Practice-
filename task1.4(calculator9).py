def calculator(num1, num2, operation, output_format='float'):
    if operation == '+':
        result = num1 + num2
    elif operation == '-':
        result = num1 - num2
    elif operation == '*':
        result = num1 * num2
    elif operation == '/':
        result = num1 / num2
    else:
        print("Invalid operator!")
        return
    
    if output_format == 'integer':
        result = round(result)
    
    print("Result:", result)

n1 = float(input("Enter first number: "))
n2 = float(input("Enter second number: "))
oper = input("Enter operation (+, -, *, /) [default = +]: ") or '+'
fmt = input("Enter output format (integer / float) [default = float]: ") or 'float'

calculator(n1, n2, oper, fmt)
