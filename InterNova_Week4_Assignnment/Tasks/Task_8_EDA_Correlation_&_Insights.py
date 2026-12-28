import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

movies = pd.read_csv("InterNova_Week4_Assignnment/Dataset/clean_data.csv")

num_data = movies.select_dtypes(include="number")
numeric_data = num_data.drop(
    columns=["Unnamed: 0"],errors="ignore"
)
corr = num_data.corr()
print(corr)

plt.figure(figsize=(10,7))
sns.heatmap(
    corr,annot=True,cmap='coolwarm',linewidths=0.5
)
plt.title("Correlation Analysis of Data")
plt.tight_layout()
plt.show()

# 1. Gross revenue has a positive correlation with votes.

# 2. Movie budget has a positive correlation with gross revenue.

# 3. Movie score has a weak positive relationship with votes.

# 4. Movie score has a weak positive relationship with runtime.

# 5. Movie budget has almost no linear correlation with movie score.
