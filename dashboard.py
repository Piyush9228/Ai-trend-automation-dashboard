import streamlit as st
from scraper import fetch_tweets
from analyzer import filter_popular
from summarizer import summarize_text
from report_generator import create_report
from config import TWEET_LIMIT, MIN_LIKES
import pandas as pd
import os

st.set_page_config(page_title="AI Twitter Analyzer", layout="wide")

st.title("AI Twitter Analyzer Dashboard")

# =========================
# LOAD HISTORY (SAFE)
# =========================
if os.path.exists("history.csv"):
    history = pd.read_csv("history.csv")
    st.subheader(" Previous Data")
    st.dataframe(history)
else:
    st.info("No history available yet.")

# =========================
# INPUTS (UPDATED )
# =========================

# CATEGORY DROPDOWN
category = st.selectbox(
    " Select Category",
    [
        "AI / ML / IT",
        "Politics & War",
        "Business & Economy",
        "Technology Trends"
    ]
)

# MAP CATEGORY → QUERY
if category == "AI / ML / IT":
    query = "AI OR Machine Learning OR Deep Learning OR IT"

elif category == "Politics & War":
    query = "politics OR war OR geopolitics OR conflict"

elif category == "Business & Economy":
    query = "business OR economy OR startups OR finance"

elif category == "Technology Trends":
    query = "technology OR innovation OR gadgets OR software"

# OPTIONAL CUSTOM INPUT (BONUS )
custom_query = st.text_input(" Custom Query (optional)")

if custom_query:
    query = custom_query

# SLIDERS
limit = st.slider("Number of Tweets", 10, 200, TWEET_LIMIT)
min_likes = st.slider(" Minimum Likes", 0, 500, MIN_LIKES)

# =========================
# RUN BUTTON
# =========================
if st.button(" Run Analysis"):
    with st.spinner("Processing..."):

        df = fetch_tweets(query, limit)
        df = filter_popular(df, min_likes)

        if df.empty:
            st.warning(" No tweets found")
        else:
            df["summary"] = df["content"].apply(summarize_text)

            # =========================
            # METRICS
            # =========================
            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric("Total Tweets", len(df))

            with col2:
                st.metric(" Top Likes", df["likes"].max())

            with col3:
                st.metric(" Avg Likes", int(df["likes"].mean()))

            # =========================
            # RESULTS
            # =========================
            st.subheader("Results")
            st.dataframe(df)

            # =========================
            # CHART
            # =========================
            st.subheader(" Likes Distribution")
            st.bar_chart(df["likes"])

            # =========================
            # SAVE HISTORY
            # =========================
            df.to_csv("history.csv", mode="a", index=False, header=not os.path.exists("history.csv"))

            # =========================
            # REPORT DOWNLOAD
            # =========================
            report_file = create_report(df)

            with open(report_file, "rb") as f:
                st.download_button(
                    "Download Report",
                    f,
                    file_name=report_file
                )

            st.success(" Done!")