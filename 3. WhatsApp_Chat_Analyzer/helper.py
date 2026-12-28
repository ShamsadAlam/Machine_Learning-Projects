from urlextract import URLExtract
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

