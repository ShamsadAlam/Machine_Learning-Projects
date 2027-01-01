import numpy as np
import pandas as pd

def medal_tally(df):

    medal_tally = df.drop_duplicates(subset=['Team', 'NOC', 'Games', 'Year','Season', 'City', 'Sport', 'Event', 'Medal'])

    medal_tally = medal_tally.groupby('NOC')[['Gold', 'Silver', 'Bronze']].sum()

    medal_tally = medal_tally.sort_values('Gold', ascending=False).reset_index()

    medal_tally['total'] = (medal_tally['Gold'] + medal_tally['Silver'] + medal_tally['Bronze'])

    return medal_tally

def country_year_list(df):
    # years list
    years = df['Year'].unique().tolist()
    years.sort()
    years.insert(0, 'Overall')

    # participated country list
    country = np.unique(df['region'].dropna().values).tolist()
    country.sort()
    country.insert(0, 'Overall') 

    return years, country

def fetch_medal_tally(df, year, country):
    medal_df = df.drop_duplicates(subset=['Team', 'NOC', 'Games', 'Year','Season','City', 'Sport', 'Event', 'Medal'])
    flag=0
    if year == 'Overall' and country == 'Overall':
        temp_df = medal_df
    if year == 'Overall' and country != 'Overall':
        flag=1
        temp_df = medal_df[medal_df['region'] == country]
    if year != 'Overall' and country == 'Overall':
        temp_df = medal_df[medal_df['Year'] == int(year)]
    if year != 'Overall' and country != 'Overall':
        temp_df = medal_df[(medal_df['Year'] == int(year)) & (medal_df['region'] == country)] 

    if flag==1:
        x = temp_df.groupby('Year').sum()[['Gold', 'Silver', 'Bronze']].sort_values('Year').reset_index()
    else:
        x = temp_df.groupby('region').sum()[['Gold', 'Silver', 'Bronze']].sort_values('Gold', ascending=False).reset_index()
    
    x['total'] = x['Gold'] + x['Silver'] + x['Bronze']

    return x

def data_over_time(df, column):
    nations_over_time = df.drop_duplicates(subset=['Year', column, 'Season'])['Year'].value_counts().reset_index().sort_values('Year')
    nations_over_time.rename(columns={'Year': 'Edition', 'count': column}, inplace=True)
    nations_over_time = nations_over_time.sort_values('Edition')
    return nations_over_time

def Most_Successful(df, sport):
    temp_df = df.dropna(subset=['Medal'])

    if sport != 'Overall':
        temp_df = temp_df[temp_df['Sport'] == sport]

    # Group, sum, and get top 15
    top_athletes = temp_df.groupby('Name')[['Gold', 'Silver', 'Bronze']].sum().sort_values('Gold', ascending=False).reset_index().head(15)

    # Merge back with df to get both Sport and region columns
    x = top_athletes.merge(df, on='Name', how='left')[['Name', 'Gold_x', 'Silver_x', 'Bronze_x', 'Sport', 'region']].drop_duplicates('Name')
    x.rename(columns={'Gold_x': 'Gold', 'Silver_x': 'Silver', 'Bronze_x': 'Bronze'}, inplace=True)

    # Add total medals column
    x['total'] = x['Gold'] + x['Silver'] + x['Bronze']

    # Reorder columns: 1. Name, 2. region, 3. Sport, 4. Gold, 5. Silver, 6. Bronze, 7. total
    x = x[['Name', 'region', 'Sport', 'Gold', 'Silver', 'Bronze', 'total']]
    return x

def yearwise_medaltally(df, country):
    temp_df = df.dropna(subset=['Medal'])
    temp_df.drop_duplicates(subset=['Team', 'NOC', 'Games', 'Year', 'City', 'Sport', 'Event', 'Medal'], inplace=True) 
    new_df = temp_df[temp_df['region'] == country]
    final_df = new_df.groupby('Year').count()['Medal'].reset_index()
    return final_df