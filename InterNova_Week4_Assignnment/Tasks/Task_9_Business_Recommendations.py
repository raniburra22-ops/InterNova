import pandas as pd

movies = pd.read_csv("InterNova_Week4_Assignnment/Dataset/clean_data.csv")

# Business insights
corr1 = movies['budget'].corr(movies['gross'])
print(" Budget and Gross Revenue :",round(corr1,2))

corr2 = movies['votes'].corr(movies['gross'])
print(" Votes and Gross Revenue :",round(corr2,2))

print("Movie Ratings :",round(movies['score'].mean(),2))

print("Movie Runtime :",round(movies['runtime'].mean(),2))
