import pandas as pd
import matplotlib.pyplot as plt

movies = pd.read_csv("InterNova_Week4_Assignnment/Dataset/movies (2).csv", sep=";", encoding="latin1")
print(movies.head())

# line chart
year_rating = movies.groupby("year")["score"].mean()

plt.figure(figsize=(10,5))
plt.plot(year_rating.index,year_rating.values,marker='o')
plt.title("Year-wise Average Movie Ratings")
plt.xlabel("Year")
plt.ylabel("Average rating")
plt.grid(True)
plt.show()

# bar graph
genre_count = movies['genre'].value_counts().head(10)
plt.figure(figsize=(10,5))
plt.bar(genre_count.index,genre_count.values)

plt.title("Top 10 Movie Genres")
plt.xlabel("Genre")
plt.ylabel("No. of movies")
plt.tight_layout()
plt.show()

# pie chart
genre_count = movies['genre'].value_counts()
top_genre = genre_count.head(5)
other_genres = genre_count.iloc[5:].sum()
labels = list(top_genre.index) + ["other genres"]
values = list(top_genre.values) + [other_genres]
plt.figure(figsize=(8,8))

plt.pie(
    values,
    labels=labels,
    autopct="%1.1f%%",
    startangle=90
)
plt.title("Movies Genres Distribution")
plt.show()

# histogram 
plt.figure(figsize=(8,5))
plt.hist(movies["score"].dropna(),bins=10,edgecolor="black")

plt.title("Distribution of Movie Ratings")
plt.xlabel("Movie Ratings")
plt.ylabel("No. of Movies")

plt.grid(axis="y")
plt.show()

# scatter plot
plt.figure(figsize=(8,5))

plt.scatter(movies["budget"],movies["gross"],alpha=0.5)
plt.title("Movie Budget vs Gross Revenue")
plt.xlabel("Movie Budget")
plt.ylabel("Gross Revenue")

plt.grid(True)
plt.show()
