import pandas as pd

# Creates a Pandas Series.
marks = [69, 58, 89, 100]
subjects = ['maths', 'english', 'science', 'hindi']
print(pd.Series(marks, index=subjects))

# Creates a DataFrame containing student or employee information.
student_data = {
    'Name': ['Riya', 'Aman', 'Priya', 'Rahul', 'Neha'],
    'Age': [20, 21, 19, 22, 20],
    'Marks': [85, 90, 78, 92, 88]
}
df = pd.DataFrame(student_data)

# Displays the DataFrame.
print(df)

# Displays the column names.
print(df.columns)

# Displays the index.
print(df.index)

# Adds a new column to the DataFrame.
df['City'] = ['Bhopal', 'Indore', 'Delhi', 'Mumbai', 'Pune']

#Displays the updated DataFrame.
print(df)