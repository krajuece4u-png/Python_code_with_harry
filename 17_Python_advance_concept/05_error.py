while True:  
    try:
        a = int(input("Enter a number1: "))
        b = int(input("Enter a number1: "))

        print(f"the sum of this two number is: {a/b}")
    

    except ValueError as ve:
        print("Invalid input! Please enter numeric values.",ve)
    
    except ZeroDivisionError as zde:
        print("Division by zero is not allowed.",zde)
    
    except Exception as e:
        print("Unkown error ocured.",e)