from textblob import TextBlob
import pandas as pd
import streamlit as st
import cleantext

st.header("Sentiment Analysis")

with st.expander("Analyze Text"):
    text = st.text_input("Text here:")

    if text:
        blob = TextBlob(text)
        st.write("Polarity:", round(blob.sentiment.polarity, 2))
        st.write("Subjectivity:", round(blob.sentiment.subjectivity, 2))

    pre = st.text_input("Clean Text:")

    if pre:
            cleaned=cleantext.clean(
                pre,
                lower=True,
                no_numbers=True,
                no_punct=True
            )
            st.write(cleaned);
with st.expander("Analyze CSV"):
    upl = st.file_uploader("Upload file")

    def score(x):
        blob = TextBlob(str(x))
        return blob.sentiment.polarity

    def analyze(x):
        if x >= 0.5:
            return "Positive"
        elif x <= -0.5:
            return "Negative"
        else:
            return "Neutral"

    if upl is not None:

        if upl.name.endswith(".csv"):
            df = pd.read_csv(upl)

        elif upl.name.endswith(".xlsx"):
            df = pd.read_excel(upl)

        else:
            st.error("Please upload a CSV or Excel file")
            st.stop()

        if "Unnamed: 0" in df.columns:
            del df["Unnamed: 0"]

        if "tweets" in df.columns:
            text_col = "tweets"
        elif "text" in df.columns:
            text_col = "text"
        else:
            st.write("Columns found:", list(df.columns))
            st.error("No tweets/text column found in the file.")
            st.stop()

        df["score"] = df[text_col].apply(score)
        df["analysis"] = df["score"].apply(analyze)

        st.write(df.head())

        csv = df.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="Download data as CSV",
            data=csv,
            file_name="sentiment.csv",
            mime="text/csv",
        )

