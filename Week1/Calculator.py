n1 = float(input('Enter the first number : '))
n2 = float(input('Enter the second number : '))
operation = input('Enter the operation to perform :')
def add(num1,num2):
    return( num1 + num2)
def sub(num1,num2):
    return(num1-num2)
def multiply(num1,num2):
    return(num1 * num2)
def divide(num1,num2):
    return(num1/num2)
if (operation == '+'):
    result = add(n1,n2)
    print('The sum of the two  numbers is ' + str(result))
elif (operation == '-'):
    result = sub(n1,n2)
    print('The difference of the two numbers is ' + str(result))
elif (operation == '*'):
    result = multiply(n1,n2)
    print('The product of the two  numbers is ' + str(result))

elif( operation == '/'):
    result = divide(n1,n2)
    print('The quotient of the two  numbers is ' + str(result))
else:
    print('Invalid operation request')