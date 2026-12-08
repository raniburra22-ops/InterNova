# Function to calculate the square of a number.
def calc_sqr(a):
    return a * a
    
    
# Function to calculate the average of three numbers.
def calc_avg(a,b,c):
    sum = (a+b+c)
    return sum / 3

# Takes user input
num = float(input("Enter a number to calculate square: "))

num1 = float(input("Enter first number for average: "))
num2 = float(input("Enter second number for average: "))
num3 = float(input("Enter third number for average: "))

square_result = calc_sqr(num)
average_result = calc_avg(num1, num2, num3)

print("Square of", num, "is:", square_result)
print("Average of three numbers is:", average_result)