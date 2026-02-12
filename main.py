import os
import re
from collections import Counter
import praw

SUBREDDIT = "VampireStocks"
POST_LIMIT = int(os.getenv("POST_LIMIT", "200"))

TICKER_RE = re.compile(r"\$([A-Z]{1,6})(?:\b|$)")
STOP = {"USD","US","CEO","CFO","SEC","FOMC","IMO","ATH","EPS","PE","AI","IPO","SPAC","ETF"}

def get_reddit():
    return praw.Reddit(
        client_id=os.environ["REDDIT_CLIENT_ID"],
        client_secret=os.environ["REDDIT_CLIENT_SECRET"],
        user_agent=os.environ["REDDIT_USER_AGENT"],
    )

def main():
    reddit = get_reddit()
    sub = reddit.subreddit(SUBREDDIT)
    hits = Counter()

    for post in sub.new(limit=POST_LIMIT):
        text = f"{post.title}\n{post.selftext or ''}"
        for t in TICKER_RE.findall(text):
            if t not in STOP:
                hits[t] += 1

    for t, n in hits.most_common(50):
        print(t, n)

if __name__ == "__main__":
    main()
