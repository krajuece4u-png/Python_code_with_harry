# 5. Exception Handling and Custom Errors
# Write a program that asks the user to enter a number and handles:
# ValueError if the input is not a number
# ZeroDivisionError if you try to divide by zero
# Create a custom exception NegativeNumberError and raise it when the user enters a negative number.

class NegativeNumberError(Exception):
    pass

while True:
    try:
        num1 = int(input("Enter the number1: "))
        num2 = int(input("Enter the number2: "))
        
        print("a/b =" ,num1/num2)

        if num1<0 or num2<0:
            raise NegativeNumberError('Negetive number is not allowed')
    except ValueError as ve:
        print("Enter a number please", ve)
    
    except ZeroDivisionError as zde:
        print("divided by zero not possiable, please enter num2 greter than 0", zde)

    except NegativeNumberError as e:
        print("Unknown error", e)


