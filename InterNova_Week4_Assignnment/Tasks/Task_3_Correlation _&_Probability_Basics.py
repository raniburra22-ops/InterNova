import numpy as np
import pandas as pd

students = pd.read_csv("InterNova_Week4_Assignnment/Dataset/student_performance_dataset.csv")

print(students[['Marks', 'Attendance']].dropna())
print("Correlation :", students['Marks'].corr(students['Attendance']))

attendance = students['Attendance'].dropna()
favourable = (attendance >= 75).sum()

total = len(attendance)

probability = favourable/total
print("probability :", probability)
print("probability percentage  :", probability*100, "%")

"""
Correlation: Correlation measures the relationship between two numerical variables. In this analysis, Marks and Attendance are selected to understand whether attendance is associated with student performance.

Probability: Probability measures the chance of an event occurring. Here, we calculate the probability of randomly selecting a student whose attendance is at least 75%.
"""