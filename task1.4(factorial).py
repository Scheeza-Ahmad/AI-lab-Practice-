def factorial(factnum):
    while factnum < 0:
        print("You entered a negative number. Factorial does not exist for negative numbers!")
        factnum = int(input("Please enter a non-negative number: "))
    fact = 1
    for v in range(1, factnum + 1):
        fact *= v
    print("The factorial of", factnum, "is", fact)
    
num = int(input("Enter the number: "))
factorial(num)
