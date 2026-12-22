
import streamlit as st
import pickle
import string
import nltk

from nltk.corpus import stopwords
from nltk.stem.porter import PorterStemmer

# Download required NLTK resources
nltk.download('punkt_tab', quiet=True)
nltk.download('stopwords', quiet=True)

ps = PorterStemmer()
stop_words = set(stopwords.words('english'))


# Text preprocessing function
def transform_text(text):

    # 1. Convert to lowercase
    text = text.lower()

    # 2. Tokenization
    text = nltk.word_tokenize(text)

    # 3. Remove special characters
    y = [word for word in text if word.isalnum()]

    # 4. Remove stopwords
    y = [word for word in y if word not in stop_words]

    # 5. Stemming
    y = [ps.stem(word) for word in y]

    return " ".join(y)


# Load trained model and vectorizer
tfidf = pickle.load(open('vectorizer.pkl', 'rb'))
model = pickle.load(open('model.pkl', 'rb'))


# Streamlit application
st.title("Email/SMS Spam Classifier")

input_sms = st.text_area("Enter your message")

if st.button("Predict"):

    if input_sms.strip():

        # 1. Preprocess
        transformed_sms = transform_text(input_sms)

        # 2. Vectorize
        vector_input = tfidf.transform([transformed_sms])

        # 3. Predict
        result = model.predict(vector_input)[0]

        # 4. Display
        if result == 1:
            st.header("Spam")
        else:
            st.header("Not Spam")

    else:
        st.warning("Please enter a message first.")
