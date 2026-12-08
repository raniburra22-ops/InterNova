# Print numbers from 1 to 20 using a for loop.
for i in range(1,21) :
    print(i)

# Print the multiplication table of any number.
n = int(input("Enter number :"))
for i in range(1,11):
    print(n*i)

# Print even numbers from 1 to 50 using a while loop.
i = 1
while i <= 50:
    if i % 2 == 0:
        print(i)
    i += 1