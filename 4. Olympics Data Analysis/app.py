
import streamlit as st
import preprocessor
import helper
import plotly.express as px
import matplotlib.pyplot as plt
import seaborn as sns


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Olympics Analysis Dashboard",
    page_icon="🏅",
    layout="wide",
    initial_sidebar_state="expanded"
)


# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>

    .block-container {
        padding-top: 1.5rem;
        padding-bottom: 2rem;
        padding-left: 2rem;
        padding-right: 2rem;
        max-width: 100%;
    }

    [data-testid="stSidebar"] {
        min-width: 250px;
        max-width: 250px;
    }

    h1 {
        font-weight: 700;
    }

    h2, h3 {
        font-weight: 600;
    }

    [data-testid="stMetric"] {
        background-color: rgba(128, 128, 128, 0.08);
        padding: 15px;
        border-radius: 10px;
    }

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# DATA PREPROCESSING
# --------------------------------------------------

df = preprocessor.preprocess()


# --------------------------------------------------
# SIDEBAR NAVIGATION
# --------------------------------------------------

st.sidebar.title("🏅 Olympics Analysis")

user_menu = st.sidebar.radio(
    "Select an Option",
    (
        "Medal Tally",
        "Overall Analysis",
        "Country wise Analysis",
        "Athlete wise Analysis"
    )
)


# ==================================================
# 1. MEDAL TALLY
# ==================================================

if user_menu == "Medal Tally":

    st.sidebar.header("Medal Tally Filters")

    years, country = helper.country_year_list(df)

    selected_year = st.sidebar.selectbox(
        "Select Year",
        years
    )

    selected_country = st.sidebar.selectbox(
        "Select Country",
        country
    )

    medal_tally = helper.fetch_medal_tally(
        df,
        selected_year,
        selected_country
    )

    # Dynamic title
    if selected_country == "Overall" and selected_year == "Overall":
        st.title("Overall Medal Tally")

    elif selected_country == "Overall":
        st.title(f"Medal Tally in {selected_year} Olympics")

    elif selected_year == "Overall":
        st.title(f"{selected_country} - Overall Performance")

    else:
        st.title(
            f"{selected_country}'s Performance in {selected_year} Olympics"
        )

    st.dataframe(
        medal_tally,
        use_container_width=True,
        hide_index=True
    )


# ==================================================
# 2. OVERALL ANALYSIS
# ==================================================

elif user_menu == "Overall Analysis":

    st.title("Olympics - Overall Analysis")

    # ----------------------------------------------
    # TOP STATISTICS
    # ----------------------------------------------

    editions = df["Year"].nunique() - 1
    cities = df["City"].nunique()
    sports = df["Sport"].nunique()
    events = df["Event"].nunique()
    athletes = df["Name"].nunique()
    nations = df["region"].nunique()

    st.subheader("Top Statistics")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Editions", editions)

    with col2:
        st.metric("Host Cities", cities)

    with col3:
        st.metric("Sports", sports)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Events", events)

    with col2:
        st.metric("Nations", nations)

    with col3:
        st.metric("Athletes", athletes)

    st.divider()

    # ----------------------------------------------
    # PARTICIPATING NATIONS OVER TIME
    # ----------------------------------------------

    st.subheader("Participating Nations Over the Years")

    nations_over_time = helper.data_over_time(df, "region")

    fig = px.line(
        nations_over_time,
        x="Edition",
        y="region",
        markers=True,
        labels={
            "Edition": "Olympic Edition",
            "region": "Number of Nations"
        }
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.divider()

    # ----------------------------------------------
    # EVENTS OVER TIME
    # ----------------------------------------------

    st.subheader("Events Over the Years")

    events_over_time = helper.data_over_time(df, "Event")

    fig = px.line(
        events_over_time,
        x="Edition",
        y="Event",
        markers=True,
        labels={
            "Edition": "Olympic Edition",
            "Event": "Number of Events"
        }
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.divider()

    # ----------------------------------------------
    # ATHLETES OVER TIME
    # ----------------------------------------------

    st.subheader("Athletes Over the Years")

    athlete_over_time = helper.data_over_time(df, "Name")

    fig = px.line(
        athlete_over_time,
        x="Edition",
        y="Name",
        markers=True,
        labels={
            "Edition": "Olympic Edition",
            "Name": "Number of Athletes"
        }
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.divider()

    # ----------------------------------------------
    # EVENTS HEATMAP
    # ----------------------------------------------

    st.subheader("Number of Events Over Time (Every Sport)")

    x = df.drop_duplicates(
        subset=["Year", "Event", "Sport", "Season"]
    )

    pivot_table = x.pivot_table(
        index="Sport",
        columns="Year",
        values="Event",
        aggfunc="count"
    ).fillna(0).astype(int)

    fig, ax = plt.subplots(figsize=(22, 12))

    sns.heatmap(
        pivot_table,
        annot=True,
        fmt="d",
        cmap="YlGnBu",
        linewidths=0.3,
        ax=ax
    )

    ax.set_xlabel("Olympic Year")
    ax.set_ylabel("Sport")
    ax.set_title("Events Distribution Across Sports and Years")

    plt.xticks(rotation=45)
    plt.yticks(rotation=0)
    plt.tight_layout()

    st.pyplot(
        fig,
        use_container_width=True
    )

    plt.close(fig)

    st.divider()

    # ----------------------------------------------
    # MOST SUCCESSFUL ATHLETES
    # ----------------------------------------------

    st.subheader("Most Successful Athletes")

    sport_list = df["Sport"].dropna().unique().tolist()
    sport_list.sort()
    sport_list.insert(0, "Overall")

    selected_sport = st.selectbox(
        "Select a Sport",
        sport_list
    )

    x = helper.Most_Successful(
        df,
        selected_sport
    )

    st.dataframe(
        x,
        use_container_width=True,
        hide_index=True
    )


# ==================================================
# 3. COUNTRY WISE ANALYSIS
# ==================================================

elif user_menu == "Country wise Analysis":

    st.title("Country Wise Analysis")

    country_list = (
        df["region"].dropna().unique().tolist()
    )

    country_list.sort()

    selected_country = st.selectbox(
        "Select a Country",
        country_list
    )

    country_df = df[df["region"] == selected_country]

    # Country participation over time
    st.subheader(
        f"{selected_country} - Performance Over the Years"
    )

    country_medal = helper.data_over_time(
        country_df,
        "Medal"
    )

    # Medal tally over time
    medal_df = country_df.dropna(subset=["Medal"])

    medal_df = medal_df.drop_duplicates(
        subset=[
            "Team", "NOC", "Games", "Year",
            "Season", "City", "Sport", "Event", "Medal"
        ]
    )

    medal_over_time = medal_df.groupby(
        ["Year", "Medal"]
    ).size().reset_index(name="Count")

    fig = px.line(
        medal_over_time,
        x="Year",
        y="Count",
        color="Medal",
        markers=True,
        title=f"{selected_country} - Medal Progression"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.divider()

    # Sports participation
    st.subheader("Sports Participation")

    sports_df = country_df.drop_duplicates(
        subset=["Year", "Sport"]
    )

    fig = px.histogram(
        sports_df,
        x="Sport",
        title=f"Sports Participation - {selected_country}"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.divider()

    # Successful athletes
    st.subheader("Most Successful Athletes")

    successful_athletes = helper.Most_Successful(
        country_df,
        "Overall"
    )

    st.dataframe(
        successful_athletes,
        use_container_width=True,
        hide_index=True
    )


# ==================================================
# 4. ATHLETE WISE ANALYSIS
# ==================================================

elif user_menu == "Athlete wise Analysis":

    st.title("Athlete Wise Analysis")

    # ----------------------------------------------
    # AGE DISTRIBUTION
    # ----------------------------------------------

    st.subheader("Age Distribution of Athletes")

    athlete_df = df.drop_duplicates(
        subset=["Name", "ID"]
    )

    fig = px.histogram(
        athlete_df,
        x="Age",
        nbins=30,
        title="Age Distribution"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.divider()

    # ----------------------------------------------
    # HEIGHT VS WEIGHT
    # ----------------------------------------------

    st.subheader("Height vs Weight Analysis")

    filtered_df = df.dropna(
        subset=["Height", "Weight", "Sex"]
    )

    fig = px.scatter(
        filtered_df,
        x="Height",
        y="Weight",
        color="Sex",
        title="Height vs Weight of Athletes",
        opacity=0.5
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.divider()

    # ----------------------------------------------
    # GENDER DISTRIBUTION
    # ----------------------------------------------

    st.subheader("Gender Distribution")

    gender_df = df["Sex"].value_counts().reset_index()
    gender_df.columns = ["Gender", "Count"]

    fig = px.pie(
        gender_df,
        names="Gender",
        values="Count",
        title="Male vs Female Participation",
        hole=0.4
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.divider()

    # ----------------------------------------------
    # MEDAL DISTRIBUTION BY GENDER
    # ----------------------------------------------

    st.subheader("Medal Distribution by Gender")

    gender_medals = df.dropna(
        subset=["Medal"]
    )

    gender_medals = gender_medals.drop_duplicates(
        subset=[
            "Team", "NOC", "Games", "Year",
            "Season", "City", "Sport", "Event", "Medal"
        ]
    )

    gender_medals = gender_medals.groupby(
        ["Sex", "Medal"]
    ).size().reset_index(name="Count")

    fig = px.bar(
        gender_medals,
        x="Sex",
        y="Count",
        color="Medal",
        barmode="group",
        title="Medals Won by Gender"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )