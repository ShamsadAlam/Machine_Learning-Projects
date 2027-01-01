
import numpy as np
import pandas as pd


# =====================================================
# 1. MEDAL TALLY
# =====================================================

def medal_tally(df):

    medal_df = df.drop_duplicates(
        subset=[
            'Team', 'NOC', 'Games', 'Year',
            'Season', 'City', 'Sport', 'Event', 'Medal'
        ]
    )

    medal_tally = medal_df.groupby('NOC')[
        ['Gold', 'Silver', 'Bronze']
    ].sum()

    medal_tally = medal_tally.sort_values(
        'Gold', ascending=False
    ).reset_index()

    medal_tally['total'] = (
        medal_tally['Gold'] +
        medal_tally['Silver'] +
        medal_tally['Bronze']
    )

    return medal_tally


# =====================================================
# 2. COUNTRY AND YEAR LIST
# =====================================================

def country_year_list(df):

    # Available Olympic years
    years = sorted(df['Year'].dropna().unique().tolist())
    years.insert(0, 'Overall')

    # Available countries
    countries = sorted(
        df['region'].dropna().unique().tolist()
    )
    countries.insert(0, 'Overall')

    return years, countries


# =====================================================
# 3. FETCH MEDAL TALLY
# =====================================================

def fetch_medal_tally(df, year, country):

    # Remove duplicate team medals
    medal_df = df.drop_duplicates(
        subset=[
            'Team', 'NOC', 'Games', 'Year',
            'Season', 'City', 'Sport', 'Event', 'Medal'
        ]
    ).copy()

    # Filter by year
    if year != 'Overall':
        medal_df = medal_df[
            medal_df['Year'] == int(year)
        ]

    # Filter by country
    if country != 'Overall':
        medal_df = medal_df[
            medal_df['region'] == country
        ]

    # Grouping according to selection
    if country == 'Overall' or year != 'Overall':

        x = medal_df.groupby('region')[
            ['Gold', 'Silver', 'Bronze']
        ].sum()

        x = x.sort_values(
            'Gold', ascending=False
        ).reset_index()

    else:

        x = medal_df.groupby('Year')[
            ['Gold', 'Silver', 'Bronze']
        ].sum()

        x = x.sort_values(
            'Year'
        ).reset_index()

    # Total medals
    x['total'] = (
        x['Gold'] +
        x['Silver'] +
        x['Bronze']
    )

    return x


# =====================================================
# 4. DATA OVER TIME
# =====================================================

def data_over_time(df, column):

    # Count unique values for the selected column
    # across each Olympic year

    temp_df = df.dropna(
        subset=['Year', column]
    )

    result = temp_df.groupby('Year')[
        column
    ].nunique().reset_index()

    result.rename(
        columns={
            'Year': 'Edition',
            column: column
        },
        inplace=True
    )

    result = result.sort_values(
        'Edition'
    ).reset_index(drop=True)

    return result


# =====================================================
# 5. MOST SUCCESSFUL ATHLETES
# =====================================================

def Most_Successful(df, sport):

    # Consider only medal-winning records
    temp_df = df.dropna(
        subset=['Medal']
    ).copy()

    # Remove duplicate team medals
    temp_df = temp_df.drop_duplicates(
        subset=[
            'Team', 'NOC', 'Games', 'Year',
            'Season', 'City', 'Sport', 'Event', 'Medal'
        ]
    )

    # Filter by sport
    if sport != 'Overall':
        temp_df = temp_df[
            temp_df['Sport'] == sport
        ]

    # Calculate medals won by each athlete
    top_athletes = temp_df.groupby('Name')[
        ['Gold', 'Silver', 'Bronze']
    ].sum().reset_index()

    # Sort by medal performance
    top_athletes = top_athletes.sort_values(
        ['Gold', 'Silver', 'Bronze'],
        ascending=False
    ).head(15)

    # Get athlete information
    athlete_info = temp_df[
        ['Name', 'region', 'Sport']
    ].drop_duplicates(
        subset=['Name']
    )

    # Merge athlete details
    result = top_athletes.merge(
        athlete_info,
        on='Name',
        how='left'
    )

    # Calculate total medals
    result['total'] = (
        result['Gold'] +
        result['Silver'] +
        result['Bronze']
    )

    # Arrange columns
    result = result[
        [
            'Name', 'region', 'Sport',
            'Gold', 'Silver', 'Bronze', 'total'
        ]
    ]

    return result.reset_index(drop=True)


# =====================================================
# 6. YEAR-WISE MEDAL TALLY OF A COUNTRY
# =====================================================

def yearwise_medaltally(df, country):

    temp_df = df.dropna(
        subset=['Medal']
    ).copy()

    # Remove duplicate team medals
    temp_df.drop_duplicates(
        subset=[
            'Team', 'NOC', 'Games', 'Year',
            'Season', 'City', 'Sport', 'Event', 'Medal'
        ],
        inplace=True
    )

    # Filter country
    temp_df = temp_df[
        temp_df['region'] == country
    ]

    # Count medals year-wise
    final_df = temp_df.groupby(
        'Year'
    ).size().reset_index(name='Medals')

    return final_df.sort_values(
        'Year'
    ).reset_index(drop=True)


# =====================================================
# 7. COUNTRY-WISE MEDAL DISTRIBUTION
# =====================================================

def country_medal_distribution(df, country):

    temp_df = df.dropna(
        subset=['Medal']
    ).copy()

    temp_df.drop_duplicates(
        subset=[
            'Team', 'NOC', 'Games', 'Year',
            'Season', 'City', 'Sport', 'Event', 'Medal'
        ],
        inplace=True
    )

    temp_df = temp_df[
        temp_df['region'] == country
    ]

    result = temp_df.groupby(
        'Medal'
    ).size().reset_index(name='Count')

    return result


# =====================================================
# 8. MEDAL DISTRIBUTION BY GENDER
# =====================================================

def gender_medal_distribution(df):

    temp_df = df.dropna(
        subset=['Medal']
    ).copy()

    temp_df.drop_duplicates(
        subset=[
            'Team', 'NOC', 'Games', 'Year',
            'Season', 'City', 'Sport', 'Event', 'Medal'
        ],
        inplace=True
    )

    result = temp_df.groupby(
        ['Sex', 'Medal']
    ).size().reset_index(name='Count')

    return result


# =====================================================
# 9. ATHLETE AGE DISTRIBUTION
# =====================================================

def athlete_age_distribution(df):

    temp_df = df.dropna(
        subset=['Age']
    ).drop_duplicates(
        subset=['ID']
    )

    return temp_df


# =====================================================
# 10. HEIGHT VS WEIGHT
# =====================================================

def height_weight_data(df):

    temp_df = df.dropna(
        subset=['Height', 'Weight', 'Sex']
    )

    return temp_df


# =====================================================
# 11. SPORTS PARTICIPATION BY COUNTRY
# =====================================================

def country_sports_participation(df, country):

    temp_df = df[
        df['region'] == country
    ]

    result = temp_df.groupby(
        'Sport'
    )['ID'].nunique().reset_index()

    result.rename(
        columns={'ID': 'Athletes'},
        inplace=True
    )

    return result.sort_values(
        'Athletes',
        ascending=False
    ).reset_index(drop=True)
