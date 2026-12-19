import numpy as np
import pandas as pd

student_data = {
    'Student_ID' : [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    'Name' : ['Riya', 'Neha', 'Ritik', 'Kamal', 'Nihal', 'Aman', 'Arjun', 'Ram', 'Vikas', 'Karan'],
    'Department' :['CSE', 'IT', 'AIDS', 'IOT', 'CSE', 'AIML', 'IT', 'AIDS', 'IOT', 'AIDS'],
    'Age': [20, 21, 19, 22, np.nan, 21, 20, 22, 19, 21],
    'Marks': [85, 70, 92, 65, 88, np.nan, 95, 75, 80, 60],
    'Attendance': [90, 75, 95, 60, 85, 70, 98, 80, np.nan, 65] 
}

df = pd.DataFrame(student_data)
df.to_csv("student_performance_dataset.csv")
print(df)

print(df.head())
print(df.tail())
print(df.shape)
print(df.columns)
print(df.dtypes)
print(df.info())
print(df.describe())
print(df.head())

print(df.isnull().sum())

df['Age'] = df['Age'].fillna(df['Age'].median())
df['Marks'] = df['Marks'].fillna(df['Marks'].mean())
df['Attendance'] = df['Attendance'].fillna(df['Attendance'].mean())
print(df)
print(df.isnull().sum())

print(df[['Name', 'Department', 'Marks']])
print(df[df['Marks'] > 80])
print(df[(df['Marks'] > 80) & (df['Attendance'] > 80)])


print(df.sort_values(by='Marks'))
print(df.sort_values(by='Marks', ascending=False))

group = df.groupby('Department')
print(group['Marks'].mean())
print(group['Marks'].sum())
print(group['Student_ID'].count())
print(group['Marks'].max())
print(group['Marks'].min())


df['Grade'] = np.where(
    df['Marks'] >= 80, 'A',
    np.where(df['Marks'] >= 60, 'B', 'C'))

pivot = pd.pivot_table(
    df,
    values='Marks',
    index='Department',
    columns='Grade',
    aggfunc='mean'
)

print(pivot)

print("Total Students:", len(df))

print("Average Marks:", np.mean(df['Marks']))

print("Highest Marks:", np.max(df['Marks']))

print("Lowest Marks:", np.min(df['Marks']))

top_student = df.loc[df['Marks'].idxmax(), 'Name']

print("Top Performing Student:", top_student)

top_department = group['Marks'].mean().idxmax()

print("Department with Highest Average Marks:", top_department)

df.to_csv("cleaned_student_performance_dataset.csv", index=False)

new_df = pd.read_csv("cleaned_student_performance_dataset.csv")
print(new_df)