# Enhanced Calculator with Multiple Operations and Error Handling

print("Welcome to the Python Calculator!")
print("Choose an operation:")
print("1. Addition (+)")
print("2. Subtraction (-)")
print("3. Multiplication (*)")
print("4. Division (/)")

try:
    # Prompt the user to choose an operation
    choice = input("Enter the number of the operation (1-4): ")
    if choice not in ['1', '2', '3', '4']:
        raise ValueError("Invalid operation choice.")

    # Prompt the user to enter two numbers
    num1 = float(input("Enter First Number: "))
    num2 = float(input("Enter Second Number: "))

    # Perform the selected operation
    if choice == '1':
        result = num1 + num2
        operation = '+'
    elif choice == '2':
        result = num1 - num2
        operation = '-'
    elif choice == '3':
        result = num1 * num2
        operation = '*'
    elif choice == '4':
        if num2 == 0:
            raise ZeroDivisionError("Cannot divide by zero.")
        result = num1 / num2
        operation = '/'

    # Display the result
    print(f"\nResult: {num1} {operation} {num2} = {result}")

except ValueError as ve:
    print(f"❌ Input error: {ve}")
except ZeroDivisionError as zde:
    print(f"❌ Math error: {zde}")
except Exception as e:
    print(f"❌ Unexpected error: {e}")
