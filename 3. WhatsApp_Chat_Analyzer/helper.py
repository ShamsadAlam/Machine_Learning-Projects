from urlextract import URLExtract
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
    x = df['user'].value_counts().head()    # top 5 most busiest users
    # precentage of messages done by each person in the group
    df = round((df['user'].value_counts()/ df.shape[0])*100,2).reset_index().rename(columns={'user':'name','count':'percent'})

    return x, df

def create_word_cloud(selected_user, df):
    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]
    wc = WordCloud(width=500, height=500, min_font_size=12, background_color='white')
    df_wc = wc.generate(df['message'].str.cat(sep=" "))

    return df_wc
