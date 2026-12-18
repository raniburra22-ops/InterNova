"""After processing the dataset:

Export the final DataFrame to a new CSV file.
Verify that the exported file contains the processed data.
Save the file properly for submission.

"""
import numpy as np
import pandas as pd
student_data1 = {
    'Student_ID': [1, 2, 3, 4, 5],
    'Name': ['Riya', 'Aman', 'Priya', 'Rahul', 'Neha'],
    'Department': ['CSE', 'IT', 'CSE', 'IT', 'CSE']
}

df1 = pd.DataFrame(student_data1)

student_data2 = {
    'Student_ID': [1, 2, 3, 4, 5],
    'Marks': [85, 70, 92, 65, 88],
    'City': ['Bhopal', 'Indore', 'Delhi', 'Bhopal', 'Pune']
}

df2 = pd.DataFrame(student_data2)

print(df1)
print(df2)

# Merge & Concatenate
# Merge two DataFrames using a common column.
merged_df = pd.merge(df1, df2, on='Student_ID')

#Concatenate two DataFrames.
df3 = pd.DataFrame({
    'Student_ID': [6, 7],
    'Name': ['Karan', 'Simran'],
    'Department': ['IT', 'CSE']
})

print(pd.concat([df1, df3], ignore_index=True))

#GroupBy
group = merged_df.groupby('Department')

#Calculate aggregate values such as sum, mean, count, minimum, or maximum.
print(group['Marks'].sum())

print(group['Marks'].mean())

print(group['Student_ID'].count())

print(group['Marks'].max())

print(group['Marks'].min())

#Pivot Table
pivot = pd.pivot_table(
    merged_df,
    values='Marks',
    index='Department',
    columns='City',
    aggfunc='mean',
    fill_value=0
)

print(pivot)
merged_df.to_csv("final_student_data.csv", index=False)

print(pd.read_csv("final_student_data.csv"))