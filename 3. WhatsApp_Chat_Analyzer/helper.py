import pandas as pd
import emoji
from urlextract import URLExtract
from collections import Counter
from wordcloud import WordCloud
extractor = URLExtract()

def fetch_stats(selected_user, df):

    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]
        
     # 1.  Fetch number of messages
    num_msg = df.shape[0]

    # 2. Fetch number of words
    words=[]
    for message in df['message']:
        words.extend(message.split())

    # 3. Number of media messages
    media_pattern = r'<(image|video|audio|sticker|GIF|document|album message)'

    num_media_msg = df['message'].str.contains(
        media_pattern,
        case=False,
        na=False
    ).sum()

    # 4. Number of Links
    links = []
    for msg in df['message']:
        links.extend(extractor.find_urls(msg))

    return num_msg, len(words), num_media_msg, len(links)

def most_busy_users(df):
    df = df[df['user'] != 'group_notification']
    x = df['user'].value_counts().head()    # top 5 most busiest users
    # precentage of messages done by each person in the group
    df = round((df['user'].value_counts()/ df.shape[0])*100,2).reset_index().rename(columns={'user':'name','count':'percent'})

    return x, df

def create_word_cloud(selected_user, df):
    f = open('stop_hinglish.txt', 'r')
    stop_words = f.read()

    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]

    # 1. Remove group notifications
    temp = df[df['user'] != 'group_notification']

    # 2. Remove media messages from DataFrame
    media_pattern = r'<(image|video|audio|sticker|GIF|document|album message)'
    media_messages = temp['message'].str.contains(
        media_pattern,
        case=False,
        na=False
    )
    temp = temp[~media_messages]

    def remove_stop_words(message):
        y = []
        for word in message.lower().split():
            if word not in stop_words:
                y.append(word)
        return " ".join(y)

    wc = WordCloud(width=500,height=500,min_font_size=10,background_color='white')
    temp['message'] = temp['message'].apply(remove_stop_words)
    df_wc = wc.generate(temp['message'].str.cat(sep=" "))
    return df_wc

def most_common_words(selected_user, df):
    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]

    # 1. Remove group notifications
    temp_df = df[df['user'] != 'group_notification']

    # 2. Remove media messages from DataFrame
    media_pattern = r'<(image|video|audio|sticker|GIF|document|album message)'
    media_messages = temp_df['message'].str.contains(
        media_pattern,
        case=False,
        na=False
    )
    temp_df = temp_df[~media_messages]

    # 3. removing stopwords from the dataframe in Hinglish Language
    f = open('stop_hinglish.txt', 'r')
    stop_words = f.read()

    words = []
    for msg in temp_df['message']:
        for word in msg.lower().split():
            if word not in stop_words:
                words.append(word)

    # storing 20 most common words
    most_common_df = pd.DataFrame(Counter(words).most_common(20))
    return most_common_df

def emoji_used(selected_user, df):
    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]
    emojis = []
    for msg in df['message']:
        emojis.extend([c for c in msg if c in emoji.EMOJI_DATA])

    emoji_df = pd.DataFrame(Counter(emojis).most_common(len(Counter(emojis))))
    return emoji_df

def monthly_timeline(selected_user, df):
    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]

    timeline = df.groupby(['year', 'month_num', 'month']).count()['message'].reset_index()

    time = []
    for i in range(timeline.shape[0]):
        time.append(timeline['month'][i] + "-" + str(timeline['year'][i]))

    timeline['time'] = time
    return timeline

def daily_timeline(selected_user, df):
    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]

    daily_timeline = df.groupby('true_date').count()['message'].reset_index()
    return daily_timeline

def week_activity_map(selected_user, df):
    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]
    
    return df['day_name'].value_counts()

def month_activity_map(selected_user, df):
    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]
    return df['month'].value_counts()

def activity_heatmap(selected_user,df):
    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]
    user_heatmap = df.pivot_table(index='day_name', columns='period', values='message', aggfunc='count').fillna(0)
    return user_heatmap
