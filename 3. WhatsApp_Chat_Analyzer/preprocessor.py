import re
import pandas as pd

def preprocess(data):

    # 1. Split messages using timestamp pattern
    messages = re.split(
        r'\n(?=\[\d{1,2}/\d{1,2}/\d{2,4},\s\d{1,2}:\d{2}:\d{2}\s[AP]M\])',
        data
    )

    # 2. Extract date, time, sender and message
    pattern = r'^\[(\d{1,2}/\d{1,2}/\d{2,4}),\s(\d{1,2}:\d{2}:\d{2}\s[AP]M)\]\s(.*)$'

    data_list = []

    for message in messages:

        match = re.match(pattern, message, re.DOTALL)

        if match:

            date = match.group(1)
            time = match.group(2)
            content = match.group(3)

            # Separate sender and message
            if content.startswith('- '):
                sender = 'group_notification'
                message_text = content[2:]

            elif ': ' in content:
                sender, message_text = content.split(': ', 1)

            else:
                sender = 'group_notification'
                message_text = content

            data_list.append([date, time, sender, message_text])

    # 3. Create DataFrame
    df = pd.DataFrame(
        data_list,
        columns=['date', 'time', 'user', 'message']
    )

    # 4. Convert date and time into datetime
    df['date'] = pd.to_datetime(
        df['date'] + ', ' + df['time'],
        format='%m/%d/%y, %I:%M:%S %p',
        errors='coerce'
    )

    # 5. Adding columns of month, day, hour, minute
    df['year'] = df['date'].dt.year
    df['month_num'] = df['date'].dt.month
    df['month'] = df['date'].dt.month_name()
    df['true_date'] = df['date'].dt.date
    df['day_num'] = df['date'].dt.day
    df['day_name'] = df['date'].dt.day_name()
    df['hour'] = df['date'].dt.hour
    df['minute'] = df['date'].dt.minute

    # Converting total day in 24 hour period-
    period = []
    for hour in df[['day_name', 'hour']]['hour']:
        if hour == 23:
            period.append(str(hour) + "-" + str('00'))
        elif hour == 0:
            period.append(str('00') + "-" + str(hour +1))
        else:
            period.append(str(hour) + "-" + str(hour+1))
    
    df['period'] = period

    return df