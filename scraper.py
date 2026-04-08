# import pandas as pd
# import random

# def fetch_tweets(query, limit):
#     topics = [
#         "AI is transforming industries",
#         "Machine Learning trends in 2026",
#         "Deep Learning breakthroughs",
#         "Future of IT automation",
#         "AI tools changing productivity"
#     ]

#     tweets = []

#     for i in range(limit):
#         tweets.append({
#             "content": random.choice(topics) + f" #{i}",
#             "likes": random.randint(10, 500),
#             "retweets": random.randint(1, 100)
#         })

#     return pd.DataFrame(tweets)
import requests
import pandas as pd

API_KEY = "Add you Api key"

def fetch_tweets(query, limit):
    url = f"https://newsapi.org/v2/everything?q={query}&pageSize={limit}&apiKey={API_KEY}"

    response = requests.get(url).json()

    data = []
    for article in response.get("articles", []):
        data.append({
            "content": article["title"],
            "likes": len(article["title"]) * 3,  # simulated popularity
            "retweets": 0
        })

    return pd.DataFrame(data)
