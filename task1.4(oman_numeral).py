def int_to_roman(num):
    val = [1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1]
    syb = ["M", "CM", "D", "CD", "C", "XC", "L", "XL", "X", "IX", "V", "IV", "I"]

    roman_num = ""

    for i in range(len(val)):
        count = num // val[i]     
        if count:
            roman_num += syb[i] * count
            num -= val[i] * count
    return roman_num

number=int(input('Enter the number : '))
print('The number ',number,' in roman is : ',int_to_roman(number))
