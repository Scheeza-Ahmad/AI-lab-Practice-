def table(num):
    print('The table of ',number,' is :')
    for i in range(0,11):
      print(num ,'*', i ,'=', num*i)


number=int(input('Enter the number : '))
table(number)