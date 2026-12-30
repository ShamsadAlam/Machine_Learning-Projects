import streamlit as st
import preprocessor, helper

df = preprocessor.preprocess()

st.sidebar.title("Olympics Analysis")
user_menu = st.sidebar.radio(
    'Select an Option',
    ('Medal Tally','Overall Analysis','Country wise Analysis','Athlete wise Analysis')
)

st.dataframe(df)

if user_menu == 'Medal Tally':
    st.sidebar.header("Model Tally")

    years, country = helper.country_year_list(df)

    selected_year = st.sidebar.selectbox("Select Year", years)
    selected_country = st.sidebar.selectbox("Select Country", country)

    # filter based data representation
    medal_tally = helper.fetch_medal_tally(df, selected_year, selected_country)
    st.dataframe(medal_tally)

    