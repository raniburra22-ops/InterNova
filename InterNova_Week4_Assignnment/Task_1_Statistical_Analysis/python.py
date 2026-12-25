import numpy as np
import pandas as pd

student = pd.read_csv("InterNova_Week4_Assignnment/Task_1_Statistical_Analysis/student_performance_dataset.csv")
print(student['Marks'].dropna())
print("Mean :", student["Marks"].mean())
print("Median :", student["Marks"].median())
print("Mode :", student["Marks"].mode().tolist())

"""
-> Mean: Mean is the average of all available student marks. It is calculated by dividing the total marks by the number of available records. The mean is 78.89.

-> Median: Median is the middle value when all marks are arranged in ascending order. The median is 80.

-> Mode: Mode is the most frequently occurring value in a dataset. In this dataset, every available mark occurs only once, so there is no unique mode.
"""