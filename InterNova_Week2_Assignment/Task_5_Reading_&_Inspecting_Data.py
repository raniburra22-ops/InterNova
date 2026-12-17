import pandas as pd

# Read the CSV file using Pandas.
movies = pd.read_csv("InterNova_Week2_Assignment/bollywood.csv")

# Display the first 5 rows using head().
print(movies.head(5))

# Display the last 5 rows using tail().
print(movies.tail(5))

# Check the number of rows and columns.
print(movies.shape)

# Display column names.
print(movies.columns)

# Check data types using dtypes.
print(movies.dtypes)

# Use info() and describe() to understand the dataset.
print(movies.info())
print(movies.describe())