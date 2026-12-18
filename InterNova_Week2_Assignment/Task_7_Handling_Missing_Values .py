import numpy as np
import pandas as pd

student_data = {
    'Name': ['Riya', 'Aman', 'Priya', 'Rahul', 'Neha'],
    'Age': [20, 21, np.nan, 22, 20],
    'Marks': [85, np.nan, 92, 55, np.nan],
    'City': ['Bhopal', 'Indore', np.nan, 'Bhopal', 'Pune']
}

df = pd.DataFrame(student_data)

# Identify missing values using isnull() / isna().
print(df.isnull())

# Count missing values in each column.
print(df.isnull().sum())

# Remove rows containing missing values.
df_drop = df.dropna()
print(df_drop)

print(df)
# Fill missing values using appropriate methods.
df_fill = df.copy()

df_fill['Age'] = df_fill['Age'].fillna(df_fill['Age'].mean())
df_fill['Marks'] = df_fill['Marks'].fillna(df_fill['Marks'].mean())
df_fill['City'] = df_fill['City'].fillna(df_fill['City'].mode()[0])

# Display the dataset before and after handling missing values.
print(df_fill)

# Briefly explain why handling missing data is important in Data Analytics.
"""1. Improves Data Quality: Makes the dataset more complete, accurate and reliable.

2. Improves Accuracy: Prevents incorrect analysis and misleading results.

3. Better Decision Making: Helps organizations make better decisions using reliable data.

4. Avoids Errors: Missing values can cause errors in calculations and machine learning models.

5. Better Visualization: Helps create meaningful charts, graphs and reports."""