import numpy as np
import pandas as pd

students = pd.read_csv("InterNova_Week4_Assignnment/Dataset/student_performance_dataset.csv")

print(students['Marks'].dropna())

print("Mean :", students['Marks'].mean())

print("Variance :", students["Marks"].var())

print("Standard Deviation :", students["Marks"].std())


"""
Variance: Variance measures how far the data values are spread from the mean. The calculated variance of student marks is 149.61, which indicates the variation in marks.

Standard Deviation: Standard deviation measures the average spread of values around the mean. The standard deviation is 12.23, indicating that student marks generally show a spread around 12.23 marks from the mean.
"""