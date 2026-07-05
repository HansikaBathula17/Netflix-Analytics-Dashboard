import plotly.express as px
from PIL import Image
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
with st.spinner("Loading Netflix Dashboard..."):
      df = load_data()
banner = Image.open("assets/netflix_banner.jpg")
# Resize (adjust these values as needed)
banner = banner.resize((1400, 500))
st.image(
    banner,
    use_container_width=True
)

# ==========================
# DASHBOARD TITLE
# ==========================

st.title("🎬 Netflix Analytics Dashboard")

st.caption(
    "Interactive Dashboard built using Python, Pandas, Plotly and Streamlit"
)
st.caption("Netflix dataset containing Movies and TV Shows.")
st.markdown("## 📊 Dashboard Overview")

st.write(
    "Analyze Netflix Movies and TV Shows using interactive charts, filters, "
    "and geographical visualizations."
)

st.divider()
# ==========================
# SIDEBAR FILTERS
# ==========================
st.sidebar.image(
    "assets/netflix_logo.png",
    width=150
)

st.sidebar.title("🎛 Dashboard Controls")

st.sidebar.markdown(
    """
Use the filters below to explore the Netflix dataset.

Select a country, content type, or search for a title.
"""
)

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

st.sidebar.markdown("---")

st.sidebar.subheader("📈 Quick Stats")

st.sidebar.metric("Titles", total_titles)
st.sidebar.metric("Movies", total_movies)
st.sidebar.metric("TV Shows", total_tvshows)

# ==========================
# KPI CARDS
# ==========================

col1, col2, col3, col4 = st.columns(4)

col1.metric("🎬 Total Titles", total_titles)
col2.metric("🎥 Movies", total_movies)
col3.metric("📺 TV Shows", total_tvshows)
col4.metric("🌍 Countries", total_countries)
st.divider()
st.success(
    f"""
### 📊 Dashboard Summary

Displaying **{total_titles} Netflix titles**

🌍 Countries: **{total_countries}**

🎥 Movies: **{total_movies}**

📺 TV Shows: **{total_tvshows}**
"""
)


# ==========================
# ROW 1
# ==========================

col1, col2 = st.columns([1,2])

# -------- Movies vs TV Shows --------
with col1:

    st.subheader("🍩 Movies vs TV Shows")

    type_counts = (
        filtered_df["type"]
        .value_counts()
        .reset_index()
    )

    type_counts.columns = ["Type", "Count"]

    fig = px.pie(
        type_counts,
        names="Type",
        values="Count",
        hole=0.6,
        color="Type"
    )
    fig.update_traces(
    textinfo="percent+label",
    pull=[0.05, 0]
)

    fig.update_layout(
        template="plotly_dark",
        height=420,
        paper_bgcolor="#111111",
        plot_bgcolor="#111111",
        margin=dict(l=20, r=20, t=40, b=20)
    )

    st.plotly_chart(fig, use_container_width=True)

with col2:

    st.subheader("🌍 Top 10 Countries")

    country_counts = (
        filtered_df["country"]
        .value_counts()
        .head(10)
        .reset_index()
    )

    country_counts.columns = ["Country", "Titles"]

    fig = px.bar(
        country_counts,
        x="Titles",
        y="Country",
        orientation="h",
        color="Titles",
        text="Titles",
        color_continuous_scale="Reds"
    )

    fig.update_traces(textposition="outside")

    fig.update_layout(
        template="plotly_dark",
        height=420,
        hovermode="x unified",
        paper_bgcolor="#111111",
        plot_bgcolor="#111111",
        margin=dict(l=20, r=20, t=40, b=20)
    )

    st.plotly_chart(fig, use_container_width=True)

st.divider()
st.subheader("🌎 Netflix Content Around the World")

country_map = (
    filtered_df["country"]
    .str.split(", ")
    .explode()
    .value_counts()
    .reset_index()
)

country_map.columns = ["Country", "Titles"]

fig = px.choropleth(
    country_map,
    locations="Country",
    locationmode="country names",
    color="Titles",
    hover_name="Country",
    color_continuous_scale="Inferno"
)

fig.update_layout(
    template="plotly_dark",
    height=420,
    paper_bgcolor="#111111",
    plot_bgcolor="#111111",
    margin=dict(l=20, r=20, t=40, b=20)
)

st.plotly_chart(fig, use_container_width=True)
st.divider()
# ==========================
# ROW 2
# ==========================

col1, col2 = st.columns(2)

# -------- Top Genres --------
with col1:

    st.subheader("🎭 Top 10 Genres")

    genre_counts = (
        filtered_df["listed_in"]
        .str.split(", ")
        .explode()
        .value_counts()
        .head(10)
        .reset_index()
    )

    genre_counts.columns = ["Genre", "Count"]

    fig = px.bar(
        genre_counts,
        x="Genre",
        y="Count",
        color="Count",
        text="Count",
        title="Top Genres"
    )

    fig.update_layout(
    template="plotly_dark",
    height=420,
    hovermode="x unified",
    paper_bgcolor="#111111",
    plot_bgcolor="#111111",
    margin=dict(l=20, r=20, t=40, b=20)
)

    st.plotly_chart(fig, use_container_width=True)


# -------- Content Added Over Years --------
with col2:

    st.subheader("📈 Content Added Over Years")

    year_counts = (
        filtered_df["year_added"]
        .value_counts()
        .sort_index()
        .reset_index()
    )

    year_counts.columns = ["Year", "Count"]

    fig = px.line(
        year_counts,
        x="Year",
        y="Count",
        markers=True,
        title="Content Added Over Years"
    )

    fig.update_layout(
    template="plotly_dark",
    height=420,
    hovermode="x unified",
    paper_bgcolor="#111111",
    plot_bgcolor="#111111",
    margin=dict(l=20, r=20, t=40, b=20)
)

    st.plotly_chart(fig, use_container_width=True)

st.divider()
# ==========================
# ROW 3
# ==========================

col1, col2 = st.columns(2)

# -------- Rating Distribution --------
with col1:

    st.subheader("⭐ Rating Distribution")

    rating_counts = (
        filtered_df["rating"]
        .value_counts()
        .reset_index()
    )

    rating_counts.columns = ["Rating", "Count"]

    fig = px.bar(
        rating_counts,
        x="Rating",
        y="Count",
        color="Count",
        text="Count",
        title="Rating Distribution"
    )

    fig.update_layout(
    template="plotly_dark",
    height=420,
    hovermode="x unified",
    paper_bgcolor="#111111",
    plot_bgcolor="#111111",
    margin=dict(l=20, r=20, t=40, b=20)
)

    st.plotly_chart(fig, use_container_width=True)


# -------- Movie Duration --------
with col2:

    st.subheader("🎥 Movie Duration")

    movie_df = filtered_df[filtered_df["type"] == "Movie"].copy()

    if not movie_df.empty:

        movie_df["duration_minutes"] = (
            movie_df["duration"]
            .str.replace(" min", "", regex=False)
            .astype(int)
        )

        fig = px.histogram(
            movie_df,
            x="duration_minutes",
            nbins=20,
            title="Movie Duration Distribution"
        )

        fig.update_layout(
            template="plotly_dark",
            height=420,
            hovermode="x unified",
            paper_bgcolor="#111111",
            plot_bgcolor="#111111",
            margin=dict(l=20, r=20, t=40, b=20)
        )

        st.plotly_chart(fig, use_container_width=True)

    else:
        st.info("No Movies available for the selected filters.")


# =====================================================
# TV SHOW SEASONS DISTRIBUTION
# =====================================================
st.divider()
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

    fig = px.histogram(
        tv_df,
        x="seasons",
        nbins=10,
        title="TV Show Seasons Distribution"
    )

    fig.update_layout(
    template="plotly_dark",
    height=420,
    hovermode="x unified",
    paper_bgcolor="#111111",
    plot_bgcolor="#111111",
    margin=dict(l=20, r=20, t=40, b=20)
)

    st.plotly_chart(fig, use_container_width=True)

else:
    st.info("No TV Shows available for the selected filters.")

# =====================================================
# FILTERED DATASET
# =====================================================

    
st.divider()

with st.expander("📋 View Filtered Dataset"):

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Displayed Records", len(filtered_df))

    with col2:
        st.metric("Columns", filtered_df.shape[1])

    st.info(
        f"Showing {len(filtered_df)} titles after applying filters."
    )

    st.dataframe(
        filtered_df,
        use_container_width=True
    )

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
<center>

<h3>🎬 Netflix Analytics Dashboard</h3>

Developed by <b>Hansika Bathula</b><br>

Python • Pandas • Plotly • Streamlit

</center>
""",
unsafe_allow_html=True
)