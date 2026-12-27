import numpy as np
import pandas as pd

movies = pd.read_csv("InterNova_Week4_Assignnment/Dataset/movies (2).csv", sep=";", encoding="latin1")
columns = ['score',"budget","gross","runtime"]

for column in columns :
    data = movies[column].dropna()

    Q1 = data.quantile(0.25)
    Q3 = data.quantile(0.75)
    IQR = Q3 - Q1

    lower_limit = Q1 - 1.5 * IQR
    upper_limit = Q3 + 1.5 * IQR 

    outliers = data[
        (data < lower_limit) | (data > upper_limit)
    ]

print("Q1 :", Q1)
print("Q3 :", Q3)
print("IQR :", IQR)
print("Lower Limit :", lower_limit)
print("Upper Limit :", upper_limit)
print("Outliers :", len(outliers))
print(outliers.tolist())