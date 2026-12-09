# Creates a text file
with open("Introduction.txt", "w") as f :
# Writes your introduction into the file.
    f.write("Hello! My name is Rani Burra. \n")
    f.write("I am pursuing B.Tech in Artificial Intelligence and Data Science.\n")
    f.write("I am interested in Python and Data Analytics.\n")
# Reads and displays the file contents.
with open("introduction.txt", "r") as file:
    data = file.read()
print(data)