import csv
import sys
import os

def load_raw_data(filename):
    """
    Loads the CSV file into a list of dictionaries exactly as it is (messy).
    """
    if not os.path.exists(filename):
        print(f"Error: The file '{filename}' was not found.")
        sys.exit(1)

    raw_tweets = []
    with open(filename, mode='r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            raw_tweets.append(row)

    return raw_tweets


def clean_data(tweets):
    """
    QUEST 1: Handle missing fields.
    - If a tweet is missing its Text, remove it from the list (ignore it).
    - If a tweet is missing Likes or Retweets, replace the blank with 0.
    - Print how many "bad" rows were fixed or removed.
    """
    cleaned_tweets = []
    fixed_or_removed_count = 0

    for tweet in tweets:
        text = tweet.get('Text', '').strip()

        # Missing text -> drop the row entirely
        if text == '':
            fixed_or_removed_count += 1
            continue

        was_fixed = False

        likes = tweet.get('Likes', '').strip()
        if likes == '':
            tweet['Likes'] = '0'
            was_fixed = True

        retweets = tweet.get('Retweets', '').strip()
        if retweets == '':
            tweet['Retweets'] = '0'
            was_fixed = True

        if was_fixed:
            fixed_or_removed_count += 1

        cleaned_tweets.append(tweet)

    print(f"Data Auditor: {fixed_or_removed_count} bad row(s) fixed or removed.")
    return cleaned_tweets


def find_viral_tweet(tweets):
    """
    QUEST 2: Loop through the list to find the tweet with the highest 'Likes'.
    Do not use the max() function.
    """
    if not tweets:
        print("No tweets available to find a viral post.")
        return None

    viral_tweet = tweets[0]
    highest_likes = int(viral_tweet['Likes'])

    for tweet in tweets:
        current_likes = int(tweet['Likes'])
        if current_likes > highest_likes:
            highest_likes = current_likes
            viral_tweet = tweet

    print("Viral Post:")
    print(f"  Username: {viral_tweet['Username']}")
    print(f"  Likes:    {viral_tweet['Likes']}")
    print(f"  Text:     {viral_tweet['Text']}")

    return viral_tweet


def custom_sort_by_likes(tweets):
    """
    QUEST 3: Implement Bubble Sort to sort the list by 'Likes' in
    descending order. NO .sort() / sorted() allowed!
    """
    sorted_tweets = tweets.copy()
    n = len(sorted_tweets)

    for i in range(n):
        for j in range(0, n - i - 1):
            likes_j = int(sorted_tweets[j]['Likes'])
            likes_next = int(sorted_tweets[j + 1]['Likes'])
            if likes_j < likes_next:
                sorted_tweets[j], sorted_tweets[j + 1] = sorted_tweets[j + 1], sorted_tweets[j]

    return sorted_tweets


def search_tweets(tweets, keyword):
    """
    QUEST 4: Search for a keyword and extract matching tweets into a new list.
    """
    matches = []
    keyword_lower = keyword.lower()

    for tweet in tweets:
        if keyword_lower in tweet['Text'].lower():
            matches.append(tweet)

    print(f"\nFound {len(matches)} tweet(s) matching '{keyword}':")
    for tweet in matches:
        print(f"  @{tweet['Username']} ({tweet['Likes']} likes): {tweet['Text']}")

    return matches


if __name__ == "__main__":
    # Load the messy data
    dataset = load_raw_data("twitter_dataset.csv")
    print(f"Loaded {len(dataset)} raw tweets.\n")

    # Quest 1: Clean the data
    clean_dataset = clean_data(dataset)
    print(f"{len(clean_dataset)} tweets remain after cleaning.\n")

    # Quest 2: Find the viral post
    find_viral_tweet(clean_dataset)
    print()

    # Quest 3: Custom sort - Top 10 Most Liked Tweets
    sorted_dataset = custom_sort_by_likes(clean_dataset)
    top_10 = sorted_dataset[:10]
    print("Top 10 Most Liked Tweets:")
    for i, tweet in enumerate(top_10, start=1):
        print(f"  {i}. @{tweet['Username']} - {tweet['Likes']} likes - {tweet['Text']}")
    print()

    # Quest 4: Search & extract
    search_word = input("Enter a keyword to search for: ")
    search_tweets(clean_dataset, search_word)
