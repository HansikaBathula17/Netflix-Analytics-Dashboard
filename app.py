import matplotlib.pyplot as plt
import streamlit as st
import pandas as pd

# ==========================
# PAGE CONFIGURATION
# ==========================

st.set_page_config(
    page_title="Netflix Analytics Dashboard",
    page_icon="🎬",
    layout="wide"
)

# ==========================
# LOAD DATA
# ==========================

@st.cache_data
def load_data():
    return pd.read_csv("data/netflix_titles_cleaned.csv")

df = load_data()

# ==========================
# DASHBOARD TITLE
# ==========================

st.title("🎬 Netflix Analytics Dashboard")
st.write("An interactive dashboard built using Python and Streamlit.")
st.caption("Netflix dataset containing Movies and TV Shows.")

# ==========================
# SIDEBAR FILTERS
# ==========================

st.sidebar.header("Filters")
st.sidebar.markdown("---")

countries = sorted(df["country"].dropna().unique())

selected_country = st.sidebar.selectbox(
    "Select Country",
    ["All"] + countries
)

selected_type = st.sidebar.selectbox(
    "Select Type",
    ["All", "Movie", "TV Show"]
)

search_title = st.sidebar.text_input("🔍 Search Title")

# ==========================
# APPLY FILTERS
# ==========================

filtered_df = df.copy()

if selected_country != "All":
    filtered_df = filtered_df[
        filtered_df["country"].str.contains(selected_country, na=False)
    ]

if selected_type != "All":
    filtered_df = filtered_df[
        filtered_df["type"] == selected_type
    ]

if search_title:
    filtered_df = filtered_df[
        filtered_df["title"].str.contains(
            search_title,
            case=False,
            na=False
        )
    ]

if filtered_df.empty:
    st.warning("No records found for the selected filters.")
    st.stop()

# ==========================
# KPI CALCULATIONS
# ==========================

total_titles = len(filtered_df)
total_movies = len(filtered_df[filtered_df["type"] == "Movie"])
total_tvshows = len(filtered_df[filtered_df["type"] == "TV Show"])
total_countries = filtered_df["country"].nunique()

# ==========================
# KPI CARDS
# ==========================

kpi1, kpi2, kpi3, kpi4 = st.columns(4)

with kpi1:
    st.metric("Total Titles", total_titles)

with kpi2:
    st.metric("Movies", total_movies)

with kpi3:
    st.metric("TV Shows", total_tvshows)

with kpi4:
    st.metric("Countries", total_countries)

# =====================================================
# CHART ROW 1
# =====================================================

col1, col2 = st.columns(2)

with col1:

    st.subheader("🎬 Movies vs TV Shows")

    type_counts = filtered_df["type"].value_counts()

    fig, ax = plt.subplots(figsize=(6,4))

    type_counts.plot(kind="bar", ax=ax)

    ax.set_xlabel("Type")
    ax.set_ylabel("Number of Titles")
    ax.set_title("Movies vs TV Shows")

    for container in ax.containers:
        ax.bar_label(container)

    st.pyplot(fig)


with col2:

    st.subheader("🌍 Top 10 Countries")

    country_counts = (
        filtered_df["country"]
        .value_counts()
        .head(10)
    )

    fig, ax = plt.subplots(figsize=(6,4))

    country_counts.plot(kind="bar", ax=ax)

    ax.set_xlabel("Country")
    ax.set_ylabel("Number of Titles")
    ax.set_title("Top 10 Countries")

    plt.xticks(rotation=45)

    for container in ax.containers:
        ax.bar_label(container)

    st.pyplot(fig)


# =====================================================
# CHART ROW 2
# =====================================================

col3, col4 = st.columns(2)

with col3:

    st.subheader("🎭 Top 10 Genres")

    genre_counts = (
        filtered_df["listed_in"]
        .str.split(", ")
        .explode()
        .value_counts()
        .head(10)
    )

    fig, ax = plt.subplots(figsize=(6,4))

    genre_counts.plot(kind="bar", ax=ax)

    ax.set_title("Top 10 Genres")
    ax.set_xlabel("Genre")
    ax.set_ylabel("Count")

    plt.xticks(rotation=45)

    for container in ax.containers:
        ax.bar_label(container)

    st.pyplot(fig)


with col4:

    st.subheader("📈 Content Added Over Years")

    year_counts = (
        filtered_df["year_added"]
        .value_counts()
        .sort_index()
    )

    fig, ax = plt.subplots(figsize=(6,4))

    ax.plot(
        year_counts.index,
        year_counts.values,
        marker="o"
    )

    ax.set_title("Content Added Over Years")
    ax.set_xlabel("Year")
    ax.set_ylabel("Number of Titles")

    plt.xticks(rotation=45)

    st.pyplot(fig)


# =====================================================
# CHART ROW 3
# =====================================================

col5, col6 = st.columns(2)

with col5:

    st.subheader("⭐ Rating Distribution")

    rating_counts = filtered_df["rating"].value_counts()

    fig, ax = plt.subplots(figsize=(6,4))

    rating_counts.plot(kind="bar", ax=ax)

    ax.set_title("Rating Distribution")
    ax.set_xlabel("Rating")
    ax.set_ylabel("Number of Titles")

    plt.xticks(rotation=45)

    for container in ax.containers:
        ax.bar_label(container)

    st.pyplot(fig)


with col6:

    st.subheader("🎥 Movie Duration Distribution")

    movie_df = filtered_df[
        filtered_df["type"] == "Movie"
    ].copy()

    movie_df["duration_minutes"] = (
        movie_df["duration"]
        .str.replace(" min", "", regex=False)
        .astype(int)
    )

    fig, ax = plt.subplots(figsize=(6,4))

    ax.hist(movie_df["duration_minutes"], bins=20)

    ax.set_title("Movie Duration Distribution")
    ax.set_xlabel("Duration (Minutes)")
    ax.set_ylabel("Number of Movies")

    st.pyplot(fig)

# =====================================================
# TV SHOW SEASONS DISTRIBUTION
# =====================================================

st.subheader("📺 TV Show Seasons Distribution")

tv_df = filtered_df[
    filtered_df["type"] == "TV Show"
].copy()

if not tv_df.empty:

    tv_df["seasons"] = (
        tv_df["duration"]
        .str.replace(" Seasons", "", regex=False)
        .str.replace(" Season", "", regex=False)
        .astype(int)
    )

    fig, ax = plt.subplots(figsize=(10,4))

    ax.hist(tv_df["seasons"], bins=15)

    ax.set_title("TV Show Seasons Distribution")
    ax.set_xlabel("Number of Seasons")
    ax.set_ylabel("Number of TV Shows")

    st.pyplot(fig)

else:
    st.info("No TV Shows available for the selected filters.")

# =====================================================
# FILTERED DATASET
# =====================================================

st.subheader("📋 Filtered Dataset")

st.info(f"Showing {len(filtered_df)} titles after applying filters.")

st.dataframe(
    filtered_df,
    use_container_width=True
)

# =====================================================
# DOWNLOAD BUTTON
# =====================================================

csv = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="📥 Download Filtered Dataset",
    data=csv,
    file_name="filtered_netflix_data.csv",
    mime="text/csv"
)

# =====================================================
# FOOTER
# =====================================================

st.markdown("---")

st.markdown(
    """
Built with ❤️ using **Python, Pandas, Matplotlib and Streamlit**

**Developed by Hansika Bathula**
"""
)