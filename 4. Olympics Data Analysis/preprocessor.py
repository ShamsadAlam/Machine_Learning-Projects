
import pandas as pd

def preprocess():

    # Read fresh datasets every time
    df = pd.read_csv('athlete_events.csv')
    region_df = pd.read_csv('noc_regions.csv')

    # Merge with region dataset
    df = df.merge(region_df, on='NOC', how='left')

    # Remove duplicate rows
    df.drop_duplicates(inplace=True)

    # One-hot encoding of Medal column
    medal_dummies = pd.get_dummies(df['Medal'])

    df = pd.concat([df, medal_dummies], axis=1)

    return df
