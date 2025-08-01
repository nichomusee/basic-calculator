
# Prompt the user to enter the first number and convert it to an integer
num1= int(input("Enter First Number:"))
  # Prompt the user to enter the seconnd  number and convert it to an integer        
num2 =int(input("Enter Second Number:"))

# Perform arithmetic operations
add= num1 + num2
mutl =num1*num2
print("the addition is", add )
print(" Multiplication is", mutl)
# Check if the second number is not zero before performing division


if num2 !=0:
    div = num1/num2
    print("The division is", div)
  
else:   
    # If num2 is zero, print an error message to avoid a crash
    print("Cannot be divided by zero")





