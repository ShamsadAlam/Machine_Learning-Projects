
import pandas as pd
import streamlit as st


@st.cache_data
def preprocess():

    # Load datasets
    df = pd.read_csv('athlete_events.csv')
    region_df = pd.read_csv('noc_regions.csv')

    # Merge country/region information
    df = df.merge(
        region_df,
        on='NOC',
        how='left'
    )

    # Remove duplicate records
    df.drop_duplicates(inplace=True)

    # One-hot encoding of medals
    medal_dummies = pd.get_dummies(
        df['Medal'],
        dtype=int
    )

    df = pd.concat(
        [df, medal_dummies],
        axis=1
    )

    # Ensure all medal columns exist
    for medal in ['Gold', 'Silver', 'Bronze']:
        if medal not in df.columns:
            df[medal] = 0

    return df
