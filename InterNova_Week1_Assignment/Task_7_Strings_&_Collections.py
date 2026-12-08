# String operations
# upper()
str = "I am studying python programming language."
print(str.upper())
# lower()
print(str.lower())
# replace()
print(str.replace("studying", "learning"))
#  find())
print(str.find("o"))

# List operations
# append()
fruits = ['apple', 'banana', 'cherry']
fruits.append("orange")
print(fruits)
# remove()
fruits.remove("banana")
print(fruits)
# sort())
list = [2,5,1,8,5,6,3,4,2,6]
list.sort()
print(list)

# Tuple 
# creation
my_tuple = ("mouse", [8, 4, 6], (1, 2, 3))
print(my_tuple)
# indexing
thistuple = (1, 3, 7, 8, 7, 5, 4, 6, 8, 5)
x = thistuple.index(8)
print(x)

# Dictionary
#storing student information
info = {
    "name" : "Rani Burra",
    "branch" : "AI&DS",
    "subject" : ["python", "SQL", "numpy", "pandas"],
    "roll_no" : "101"
}
print(info)

# Set operations 
# add()
set = {'apple', 1, 3, 'banana', 4.5, 99, 'cherry',}
set.add(100)
print(set)
# remove()
set.remove(4.5)
print(set)