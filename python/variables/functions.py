def check_number(number):
    if number % 2 == 0:
        return "Even number"
    else:
        return "Odd number"
    
value = int(input("Enter a number: "))
result = check_number(value)
print(result)