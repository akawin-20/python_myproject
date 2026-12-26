while True:
    try:
        a = float(input("Enter number only: "))
        b = float(input("Enter another number: "))
        result = a / b
        print(f"The result of {a} divided by {b} is: {result}")
        break
    except ValueError:
        print("Please enter valid numbers.")
    except ZeroDivisionError:
        print("The second number cannot be zero.")