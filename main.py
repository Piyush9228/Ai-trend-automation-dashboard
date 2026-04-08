from scraper import fetch_tweets
from analyzer import filter_popular
from summarizer import summarize_text
from report_generator import create_report
# from email_sender import send_email
from config import QUERY, TWEET_LIMIT, MIN_LIKES

def run():
    print("Fetching tweets...")
    df = fetch_tweets(QUERY, TWEET_LIMIT)

    print("Filtering popular tweets...")
    df = filter_popular(df, MIN_LIKES)

    if df.empty:
        print("No tweets found!")
        return

    print("Summarizing tweets...")
    df["summary"] = df["content"].apply(summarize_text)

    print("Generating report...")
    report_file = create_report(df)

    print("Report saved:", report_file)

    # Uncomment if you want email
    # send_email(report_file)

if __name__ == "__main__":
    run()