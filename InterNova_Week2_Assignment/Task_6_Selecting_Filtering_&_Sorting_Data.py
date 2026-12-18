import pandas as pd 
student_data = {
    'Name': ['Riya', 'Aman', 'Priya', 'Rahul', 'Neha', 'Karan'],
    'Age': [20, 21, 19, 22, 20, 21],
    'Marks': [85, 65, 92, 55, 78, 95],
    'City': ['Bhopal', 'Indore', 'Delhi', 'Bhopal', 'Pune', 'Indore']
}
df = pd.DataFrame(student_data)
print(df)

# Select specific columns.
print(df[['Name', 'Marks']])

# Select specific rows.
print(df.iloc[3])

# Filter records based on a condition.
print(df[df['Marks'] > 80])

# Apply multiple filtering conditions. 
print(df[(df['Marks'] > 80) & (df['Age'] < 21)])

# Sort data in ascending order.
print(df.sort_values(by='Marks', ascending=True))

# Sort data in descending order.
print(df.sort_values(by='Marks', ascending=False))

