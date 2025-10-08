def triangle():
    rows = int(input("Enter the number of rows: "))
    value = 1
    row = 1
    while row <= rows:
        column = 1
        while column <= row:
            if column != row:
                print(value, ' ', sep='', end='')
            else:
                print(value)
            value = value + 1
            column = column + 1
        row = row + 1

triangle()
