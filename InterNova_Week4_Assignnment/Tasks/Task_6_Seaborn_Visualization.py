import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

movies = pd.read_csv("InterNova_Week4_Assignnment/Dataset/movies (2).csv", sep=";", encoding="latin1")
print(movies.head())

#count plot
plt.figure(figsize=(10,5))

top_genre = movies["genre"].value_counts().head(10).index

sns.countplot(
    data=movies[movies["genre"].isin(top_genre)],y="genre",order=top_genre
)

plt.title("Top 10 Movie Genres")
plt.xlabel("No. of Movies")
plt.ylabel("Genre")
plt.tight_layout()
plt.show()

# Box plot
plt.figure(figsize=(8,5))
sns.boxplot(data=movies, x="score")

plt.title("Distribution of Movie Ratings")
plt.xlabel("Movie Score")
plt.show()

# Heatmap
plt.figure(figsize=(10,7))
numeric_data = movies.select_dtypes(include="number")
correlation = numeric_data.corr()
sns.heatmap(
    correlation,annot=True,cmap='coolwarm',linewidths=0.5
)
plt.title("Correlation Heatmap of Movies Dataset")
plt.tight_layout()
plt.show()

# Pair plot
pair_data = movies[['score','votes','budget','gross','runtime']].dropna()
pair_data = pair_data.sample(n=min(300,len(pair_data)),random_state=42)
sns.pairplot(pair_data,corner=True)
plt.suptitle("Pair plot of movies data", y=1.02)
plt.show()