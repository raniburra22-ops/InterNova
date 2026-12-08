num1 = float(input("Enter the first number : "))
num2 = float(input("Enter the second number : "))
operator = input("Enter an operator : ")

if operator  == "+":
    result = num1 + num2
elif operator == "-":
    result = num1 - num2
elif operator == "*":
    result = num1 * num2
elif operator == "/":
    if num2 != 0:
            result = num1 / num2
    else:
        print("Error: Cannot perform divided by zero.")
elif operator == "%":
    if num2 != 0:
        result = num1 % num2
    else:
        print("Error: Cannot perform modulus by zero.")
else:
    print("Invalid operator selected.")

print("Result : ", result)