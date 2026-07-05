import pandas as pd

# ==========================
# LOAD CLEANED DATA
# ==========================

df = pd.read_csv("data/netflix_titles_cleaned.csv")

print("Dataset Loaded Successfully!")

print("\nShape:")
print(df.shape)

# ==========================
# BUSINESS QUESTION 1
# Movies vs TV Shows
# ==========================

content_count = df["type"].value_counts()

print("\nMovies vs TV Shows")
print(content_count)

import matplotlib.pyplot as plt

# Create a larger figure
plt.figure(figsize=(6, 5))

# Create the bar chart
ax = content_count.plot(kind="bar")

# Add title and labels
plt.title("Netflix Content Distribution")
plt.xlabel("Content Type")
plt.ylabel("Number of Titles")

# Add values on top of each bar
for container in ax.containers:
    ax.bar_label(container)

# Adjust layout
plt.tight_layout()

plt.savefig("charts/movies_vs_tvshows.png")

# Display chart
plt.show()

# ==========================
# BUSINESS QUESTION 2
# Top Countries
# ==========================

country_df = df.copy()

# Remove rows where country is missing
country_df = country_df.dropna(subset=["country"])

# Split countries
country_df["country"] = country_df["country"].str.split(",")

# Create one row per country
country_df = country_df.explode("country")

# Remove extra spaces
country_df["country"] = country_df["country"].str.strip()

# Count countries
top_countries = country_df["country"].value_counts().head(10)

print("\nTop 10 Countries")
print(top_countries)

# ==========================
# TOP 10 COUNTRIES BAR CHART
# ==========================

plt.figure(figsize=(10,6))

ax = top_countries.plot(kind="bar")

plt.title("Top 10 Countries by Netflix Content")
plt.xlabel("Country")
plt.ylabel("Number of Titles")

# Add values above bars
for container in ax.containers:
    ax.bar_label(container)

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("charts/top_10_countries.png")

plt.show()

# ==========================
# BUSINESS QUESTION 3
# Top Genres
# ==========================

genre_df = df.copy()

# Split genres into a list
genre_df["listed_in"] = genre_df["listed_in"].str.split(",")

# Create one row for each genre
genre_df = genre_df.explode("listed_in")

# Remove extra spaces
genre_df["listed_in"] = genre_df["listed_in"].str.strip()

# Count genres
top_genres = genre_df["listed_in"].value_counts().head(10)

print("\nTop 10 Genres")
print(top_genres)

# ==========================
# TOP 10 GENRES CHART
# ==========================

plt.figure(figsize=(10,6))

ax = top_genres.plot(kind="barh")

plt.title("Top 10 Netflix Genres")
plt.xlabel("Number of Titles")
plt.ylabel("Genre")

# Add values at the end of each bar
for container in ax.containers:
    ax.bar_label(container)

plt.tight_layout()

plt.savefig("charts/top_10_genres.png")

plt.close()

# ==========================
# BUSINESS QUESTION 4
# Content Added Over Years
# ==========================

content_by_year = df.groupby("year_added").size()

# Sort years in ascending order
content_by_year = content_by_year.sort_index()

print("\nContent Added Each Year")
print(content_by_year)

# ==========================
# CONTENT ADDED OVER YEARS CHART
# ==========================

plt.figure(figsize=(10,6))

ax = content_by_year.plot(
    kind="line",
    marker="o",
    linewidth=2
)

plt.title("Netflix Content Added Over the Years")
plt.xlabel("Year")
plt.ylabel("Number of Titles")

plt.grid(True)

plt.tight_layout()

plt.savefig("charts/content_added_over_years.png")

plt.show()

# ==========================
# BUSINESS QUESTION 5
# Rating Distribution
# ==========================

rating_count = df["rating"].value_counts()

print("\nRating Distribution")
print(rating_count)

# ==========================
# RATING DISTRIBUTION CHART
# ==========================

plt.figure(figsize=(10,6))

ax = rating_count.plot(
    kind="bar"
)

plt.title("Netflix Content Ratings")
plt.xlabel("Rating")
plt.ylabel("Number of Titles")

# Add value labels
for container in ax.containers:
    ax.bar_label(container)

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("charts/rating_distribution.png")

plt.show()

# ==========================
# BUSINESS QUESTION 6
# Movie Duration Analysis
# ==========================

movies_df = df[df["type"] == "Movie"]

print("\nNumber of Movies:")
print(movies_df.shape)

# Extract only the numeric part from duration
movies_df["duration_minutes"] = movies_df["duration"].str.replace(" min", "")

# Convert the values to integers
movies_df["duration_minutes"] = movies_df["duration_minutes"].astype(int)

print("\nMovie Duration Preview")
print(movies_df[["title", "duration", "duration_minutes"]].head())

# ==========================
# Movie Duration Statistics
# ==========================

print("\nMovie Duration Statistics")

print("Average Duration:",
      round(movies_df["duration_minutes"].mean(), 2), "minutes")

print("Shortest Movie:",
      movies_df["duration_minutes"].min(), "minutes")

print("Longest Movie:",
      movies_df["duration_minutes"].max(), "minutes")

# ==========================
# MOVIE DURATION HISTOGRAM
# ==========================

plt.figure(figsize=(10,6))

plt.hist(
    movies_df["duration_minutes"],
    bins=20,
    edgecolor="black"
)

plt.title("Distribution of Movie Durations")
plt.xlabel("Duration (Minutes)")
plt.ylabel("Number of Movies")

plt.tight_layout()

plt.savefig("charts/movie_duration_distribution.png")

plt.show()

# ==========================
# BUSINESS QUESTION 7
# TV Show Seasons Analysis
# ==========================

tv_df = df[df["type"] == "TV Show"]

print("\nNumber of TV Shows:")
print(tv_df.shape)

# Extract season number

tv_df["seasons"] = (
    tv_df["duration"]
    .str.replace(" Seasons", "")
    .str.replace(" Season", "")
    .astype(int)
)

print("\nTV Show Seasons Preview")

print(tv_df[["title", "duration", "seasons"]].head())

print("\nTV Show Season Statistics")

print("Average Seasons:",
      round(tv_df["seasons"].mean(), 2))

print("Minimum Seasons:",
      tv_df["seasons"].min())

print("Maximum Seasons:",
      tv_df["seasons"].max())

# ==========================
# TV SHOW SEASONS HISTOGRAM
# ==========================

plt.figure(figsize=(10,6))

plt.hist(
    tv_df["seasons"],
    bins=17,
    edgecolor="black"
)

plt.title("Distribution of TV Show Seasons")
plt.xlabel("Number of Seasons")
plt.ylabel("Number of TV Shows")

plt.tight_layout()

plt.savefig("charts/tv_show_seasons_distribution.png")

plt.show()