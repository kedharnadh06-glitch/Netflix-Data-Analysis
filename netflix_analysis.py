import pandas as pd
import matplotlib.pyplot as plt

# -------------------------------
# Load Dataset
# -------------------------------

df = pd.read_csv("netflix_titles.csv")

print("First 5 Rows")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nMissing Values:")
print(df.isnull().sum())

# -------------------------------
# Data Cleaning
# -------------------------------

df["director"] = df["director"].fillna("Unknown")
df["cast"] = df["cast"].fillna("Unknown")
df["country"] = df["country"].fillna("Unknown")
df["rating"] = df["rating"].fillna("Not Rated")

# -------------------------------
# Movies vs TV Shows (Bar Chart)
# -------------------------------

type_counts = df["type"].value_counts()

plt.figure(figsize=(8, 5))
type_counts.plot(kind="bar")
plt.title("Movies vs TV Shows")
plt.xlabel("Type")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig("movies_vs_tvshows.png")

# -------------------------------
# Content Added Per Year
# -------------------------------

df["date_added"] = pd.to_datetime(df["date_added"], errors="coerce")
df["year_added"] = df["date_added"].dt.year

yearly_content = df["year_added"].value_counts().sort_index()

plt.figure(figsize=(12, 6))
yearly_content.plot(kind="line", marker="o")
plt.title("Netflix Content Added Per Year")
plt.xlabel("Year")
plt.ylabel("Number of Titles")
plt.grid(True)
plt.tight_layout()
plt.savefig("content_added_per_year.png")

# -------------------------------
# Top 10 Countries
# -------------------------------

country_counts = (
    df["country"]
    .str.split(",")
    .explode()
    .str.strip()
    .value_counts()
    .head(10)
)

plt.figure(figsize=(12, 6))
country_counts.plot(kind="bar")
plt.title("Top 10 Countries Producing Netflix Content")
plt.xlabel("Country")
plt.ylabel("Count")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("top_countries.png")

# -------------------------------
# Top 10 Genres
# -------------------------------

genres = (
    df["listed_in"]
    .str.split(",")
    .explode()
    .str.strip()
)

top_genres = genres.value_counts().head(10)

plt.figure(figsize=(12, 6))
top_genres.plot(kind="bar")
plt.title("Top 10 Genres on Netflix")
plt.xlabel("Genre")
plt.ylabel("Count")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("top_genres.png")

# -------------------------------
# Ratings Distribution
# -------------------------------

rating_counts = df["rating"].value_counts().head(10)

plt.figure(figsize=(12, 6))
rating_counts.plot(kind="bar")
plt.title("Ratings Distribution")
plt.xlabel("Rating")
plt.ylabel("Count")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("ratings_distribution.png")

# -------------------------------
# Top 10 Directors
# -------------------------------

top_directors = (
    df["director"]
    .dropna()
    .value_counts()
    .head(10)
)

plt.figure(figsize=(12, 6))
top_directors.plot(kind="bar")
plt.title("Top 10 Directors on Netflix")
plt.xlabel("Director")
plt.ylabel("Number of Titles")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("top_directors.png")

# -------------------------------
# Movies vs TV Shows (Pie Chart)
# -------------------------------

plt.figure(figsize=(8, 8))
plt.pie(
    type_counts,
    labels=type_counts.index,
    autopct="%1.1f%%"
)
plt.title("Movies vs TV Shows Distribution")
plt.tight_layout()
plt.savefig("movies_vs_tvshows_pie.png")

# -------------------------------
# Netflix Content Growth
# -------------------------------

release_year_data = (
    df["release_year"]
    .value_counts()
    .sort_index()
)

plt.figure(figsize=(12, 6))
plt.plot(
    release_year_data.index,
    release_year_data.values,
    marker="o"
)
plt.title("Netflix Content Growth Over Years")
plt.xlabel("Year")
plt.ylabel("Number of Titles")
plt.grid(True)
plt.tight_layout()
plt.savefig("content_growth.png")

# -------------------------------
# Summary Statistics
# -------------------------------

print("\nTop 10 Countries:")
print(country_counts)

print("\nTop 10 Genres:")
print(top_genres)

print("\nTop 10 Directors:")
print(top_directors)

print("\nMovies:", len(df[df["type"] == "Movie"]))
print("TV Shows:", len(df[df["type"] == "TV Show"]))

# -------------------------------
# Show All Charts
# -------------------------------

plt.show()