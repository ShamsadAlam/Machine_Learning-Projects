
import streamlit as st
import preprocessor
import helper

import plotly.express as px
import matplotlib.pyplot as plt
import seaborn as sns


# =====================================================
# 1. PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Olympics Analysis Dashboard",
    page_icon="🏅",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =====================================================
# 2. CUSTOM CSS
# =====================================================

st.markdown("""
<style>

.block-container {
    max-width: 100%;
    padding: 1.5rem 2rem 2rem 2rem;
}

[data-testid="stSidebar"] {
    min-width: 250px;
}

[data-testid="stMetric"] {
    padding: 15px;
    border-radius: 10px;
    background-color: rgba(128, 128, 128, 0.08);
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# 3. LOAD DATA
# =====================================================

df = preprocessor.preprocess()


# =====================================================
# 4. SIDEBAR NAVIGATION
# =====================================================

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


# =====================================================
# 5. MEDAL TALLY
# =====================================================

if user_menu == "Medal Tally":

    st.sidebar.header("Medal Tally Filters")

    years, countries = helper.country_year_list(df)

    selected_year = st.sidebar.selectbox(
        "Select Year",
        years
    )

    selected_country = st.sidebar.selectbox(
        "Select Country",
        countries
    )

    medal_tally = helper.fetch_medal_tally(
        df,
        selected_year,
        selected_country
    )

    # Dynamic heading
    if selected_country == "Overall" and selected_year == "Overall":
        st.title("Overall Medal Tally")

    elif selected_country == "Overall":
        st.title(f"Medal Tally - {selected_year} Olympics")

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


# =====================================================
# 6. OVERALL ANALYSIS
# =====================================================

elif user_menu == "Overall Analysis":

    st.title("Olympics - Overall Analysis")

    # -----------------------------------------------
    # TOP STATISTICS
    # -----------------------------------------------

    st.subheader("Top Statistics")

    editions = df['Year'].nunique() - 1
    cities = df['City'].nunique()
    sports = df['Sport'].nunique()
    events = df['Event'].nunique()
    athletes = df['Name'].nunique()
    nations = df['region'].nunique()

    col1, col2, col3 = st.columns(3)

    col1.metric("Olympic Editions", editions)
    col2.metric("Host Cities", cities)
    col3.metric("Sports", sports)

    col1, col2, col3 = st.columns(3)

    col1.metric("Events", events)
    col2.metric("Nations", nations)
    col3.metric("Athletes", athletes)

    st.divider()

    # -----------------------------------------------
    # PARTICIPATING NATIONS OVER TIME
    # -----------------------------------------------

    st.subheader("Participating Nations Over the Years")

    nations_over_time = helper.data_over_time(
        df, 'region'
    )

    fig = px.line(
        nations_over_time,
        x='Edition',
        y='region',
        markers=True,
        title="Number of Participating Nations"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.divider()

    # -----------------------------------------------
    # EVENTS OVER TIME
    # -----------------------------------------------

    st.subheader("Events Over the Years")

    events_over_time = helper.data_over_time(
        df, 'Event'
    )

    fig = px.line(
        events_over_time,
        x='Edition',
        y='Event',
        markers=True,
        title="Number of Events"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.divider()

    # -----------------------------------------------
    # ATHLETES OVER TIME
    # -----------------------------------------------

    st.subheader("Athletes Over the Years")

    athlete_over_time = helper.data_over_time(
        df, 'Name'
    )

    fig = px.line(
        athlete_over_time,
        x='Edition',
        y='Name',
        markers=True,
        title="Number of Participating Athletes"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.divider()

    # -----------------------------------------------
    # EVENTS HEATMAP
    # -----------------------------------------------

    st.subheader("Number of Events Over Time (Every Sport)")

    heatmap_df = df.drop_duplicates(
        subset=['Year', 'Event', 'Sport', 'Season']
    )

    pivot_table = heatmap_df.pivot_table(
        index='Sport',
        columns='Year',
        values='Event',
        aggfunc='count'
    ).fillna(0).astype(int)

    fig, ax = plt.subplots(figsize=(22, 12))

    sns.heatmap(
        pivot_table,
        annot=True,
        fmt='d',
        cmap='YlGnBu',
        linewidths=0.3,
        ax=ax
    )

    ax.set_xlabel("Olympic Year")
    ax.set_ylabel("Sport")
    ax.set_title("Events Distribution Across Sports and Years")

    plt.xticks(rotation=45)
    plt.tight_layout()

    st.pyplot(
        fig,
        use_container_width=True
    )

    plt.close(fig)

    st.divider()

    # -----------------------------------------------
    # MOST SUCCESSFUL ATHLETES
    # -----------------------------------------------

    st.subheader("Most Successful Athletes")

    sport_list = sorted(
        df['Sport'].dropna().unique().tolist()
    )

    sport_list.insert(0, 'Overall')

    selected_sport = st.selectbox(
        "Select a Sport",
        sport_list
    )

    successful_athletes = helper.Most_Successful(
        df,
        selected_sport
    )

    st.dataframe(
        successful_athletes,
        use_container_width=True,
        hide_index=True
    )


# =====================================================
# 7. COUNTRY-WISE ANALYSIS
# =====================================================

elif user_menu == "Country wise Analysis":

    st.title("Country Wise Analysis")

    countries = sorted(
        df['region'].dropna().unique().tolist()
    )

    selected_country = st.selectbox(
        "Select a Country",
        countries
    )

    country_df = df[
        df['region'] == selected_country
    ]

    # -----------------------------------------------
    # COUNTRY MEDAL PROGRESSION
    # -----------------------------------------------

    st.subheader(
        f"{selected_country} - Medal Progression"
    )

    medal_progression = helper.yearwise_medaltally(
        df,
        selected_country
    )

    fig = px.line(
        medal_progression,
        x='Year',
        y='Medals',
        markers=True,
        title="Total Medals Won Over the Years"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.divider()

    # -----------------------------------------------
    # MEDAL DISTRIBUTION
    # -----------------------------------------------

    st.subheader("Medal Distribution")

    medal_distribution = helper.country_medal_distribution(
        df,
        selected_country
    )

    fig = px.pie(
        medal_distribution,
        names='Medal',
        values='Count',
        hole=0.4,
        title="Gold, Silver and Bronze Distribution"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.divider()

    # -----------------------------------------------
    # SPORTS PARTICIPATION
    # -----------------------------------------------

    st.subheader("Sports Participation")

    sports_data = helper.country_sports_participation(
        df,
        selected_country
    )

    fig = px.bar(
        sports_data.head(15),
        x='Sport',
        y='Athletes',
        title="Athletes Participating in Different Sports"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.divider()

    # -----------------------------------------------
    # MOST SUCCESSFUL ATHLETES
    # -----------------------------------------------

    st.subheader("Most Successful Athletes")

    successful_athletes = helper.Most_Successful(
        country_df,
        'Overall'
    )

    st.dataframe(
        successful_athletes,
        use_container_width=True,
        hide_index=True
    )


# =====================================================
# 8. ATHLETE-WISE ANALYSIS
# =====================================================

elif user_menu == "Athlete wise Analysis":

    st.title("Athlete Wise Analysis")

    # -----------------------------------------------
    # AGE DISTRIBUTION
    # -----------------------------------------------

    st.subheader("Age Distribution of Athletes")

    age_df = helper.athlete_age_distribution(df)

    fig = px.histogram(
        age_df,
        x='Age',
        nbins=30,
        title="Age Distribution of Athletes"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.divider()

    # -----------------------------------------------
    # HEIGHT VS WEIGHT
    # -----------------------------------------------

    st.subheader("Height vs Weight Analysis")

    height_weight_df = helper.height_weight_data(df)

    fig = px.scatter(
        height_weight_df,
        x='Height',
        y='Weight',
        color='Sex',
        opacity=0.5,
        title="Height vs Weight of Athletes"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.divider()

    # -----------------------------------------------
    # GENDER DISTRIBUTION
    # -----------------------------------------------

    st.subheader("Gender Distribution")

    gender_df = df['Sex'].value_counts().reset_index()

    gender_df.columns = ['Gender', 'Count']

    fig = px.pie(
        gender_df,
        names='Gender',
        values='Count',
        hole=0.4,
        title="Male vs Female Participation"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.divider()

    # -----------------------------------------------
    # MEDAL DISTRIBUTION BY GENDER
    # -----------------------------------------------

    st.subheader("Medal Distribution by Gender")

    gender_medals = helper.gender_medal_distribution(df)

    fig = px.bar(
        gender_medals,
        x='Sex',
        y='Count',
        color='Medal',
        barmode='group',
        title="Medals Won by Gender"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.divider()

    # -----------------------------------------------
    # TOP ATHLETES
    # -----------------------------------------------

    st.subheader("Top 15 Athletes")

    top_athletes = helper.Most_Successful(
        df,
        'Overall'
    )

    st.dataframe(
        top_athletes,
        use_container_width=True,
        hide_index=True
    )
