# Import the Pandas library
import pandas as pd

# ==========================
# LOAD DATA
# ==========================

df = pd.read_csv("data/netflix_titles.csv")

# Create a copy for cleaning
clean_df = df.copy()

print("Original Dataset Shape:")
print(clean_df.shape)

# ==========================
# CLEANING
# ==========================

# Remove rows with missing date_added
clean_df = clean_df.dropna(subset=["date_added"])

print("\nShape after removing missing date_added:")
print(clean_df.shape)

# Fill missing ratings
clean_df["rating"] = clean_df["rating"].fillna("Not Rated")

print("\nMissing ratings after filling:")
print(clean_df["rating"].isnull().sum())

# Remove rows with missing duration
clean_df = clean_df.dropna(subset=["duration"])

print("\nShape after removing missing duration:")
print(clean_df.shape)

# Remove extra spaces from date_added
clean_df["date_added"] = clean_df["date_added"].str.strip()

# Convert to datetime
clean_df["date_added"] = pd.to_datetime(clean_df["date_added"])

# Create year_added column
clean_df["year_added"] = clean_df["date_added"].dt.year

# Create month_added column
clean_df["month_added"] = clean_df["date_added"].dt.month_name()

print("\nNew Columns Preview:")
print(clean_df[["date_added", "year_added", "month_added"]].head())

print("\nData type of date_added after conversion:")
print(clean_df["date_added"].dtype)


# ==========================
# VERIFICATION
# ==========================

print("\nRemaining Missing Values:")
print(clean_df.isnull().sum())

print("\nDuplicate Rows:")
print(clean_df.duplicated().sum())

# ==========================
# SAVE CLEANED DATA
# ==========================

clean_df.to_csv("data/netflix_titles_cleaned.csv", index=False)

print("\n✅ Cleaned dataset saved successfully!")