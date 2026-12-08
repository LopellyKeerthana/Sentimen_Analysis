import streamlit as st
from textblob import TextBlob
from cleantext import clean

st.title("Sentiment Analysis Web App")

text = st.text_area("Enter Text")

if st.button("Analyze"):
    cleaned_text = clean(text)

    analysis = TextBlob(cleaned_text)
    polarity = analysis.sentiment.polarity

    if polarity > 0:
        sentiment = "Positive 😊"
    elif polarity < 0:
        sentiment = "Negative 😔"
    else:
        sentiment = "Neutral 😐"

    st.write("Sentiment:", sentiment)
    st.write("Polarity Score:", polarity)