try:
    a = int(input("Enter a value: "))
    b = int(input("Enter b value: "))
    result = a / b
except ZeroDivisionError:
    print("Division by zero is not allowed.")
except ValueError:
    print("Please enter a valid numbers.")
else:
    print("Result:", result)
finally:
    print("Program completed.")