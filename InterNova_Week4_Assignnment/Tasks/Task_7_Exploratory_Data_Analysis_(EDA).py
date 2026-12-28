import pandas as pd

movies = pd.read_csv("InterNova_Week4_Assignnment/Dataset/movies (2).csv", sep=';',encoding='latin1')
print(movies.head())
print(movies.info())
print(movies.shape)
print(movies.isnull().sum())
print(movies.duplicated().sum())

cleaned_data = movies.copy()
cleaned_data['rating'] = cleaned_data['rating'].fillna('unknown')
cleaned_data['writer'] = cleaned_data['writer'].fillna('unknown')
cleaned_data['star'] = cleaned_data['star'].fillna('unknown')
cleaned_data['company'] = cleaned_data['company'].fillna('unknown')
cleaned_data['gross'] = cleaned_data['gross'].fillna(cleaned_data['gross'].median())

print(cleaned_data.isnull().sum())
print(cleaned_data.duplicated().sum())

cleaned_data.to_csv("InterNova_Week4_Assignnment/Dataset/clean_data.csv")
