# Lab 2: The Social Media Data Detective

A Python + Bash toolkit for cleaning, analyzing, and searching a Twitter dataset.

## Files

- `data-detective.py` — Cleans the raw dataset, finds the most-liked tweet, sorts tweets by likes using a custom Bubble Sort, and lets you search tweets by keyword.
- `feed-analyzer.sh` — A Bash one-liner pipeline that finds the Top 5 most active users by tweet count.
- `twitter_dataset.csv` — The dataset used for testing.

## Requirements

- Python 3
- Bash (Linux/macOS/WSL)

## Usage

### 1. Run the Python Data Detective

Make sure `twitter_dataset.csv` is in the same directory as `data-detective.py`, then run:

```bash
python3 data-detective.py
```

The script will:
1. Load the raw dataset and report how many tweets were loaded.
2. Clean the data — drop tweets missing `Text`, and replace missing `Likes`/`Retweets` with `0`. Reports how many rows were fixed/removed.
3. Print the single most-liked ("viral") tweet.
4. Sort all tweets by `Likes` (descending) using a custom Bubble Sort implementation (no built-in `.sort()`/`sorted()`/`max()`), and print the Top 10.
5. Prompt you to enter a keyword, then print every tweet containing that keyword (case-insensitive).

### 2. Run the Bash Feed Analyzer

```bash
chmod +x feed-analyzer.sh
./feed-analyzer.sh twitter_dataset.csv
```

This extracts the `Username` column, counts how many tweets each user posted, and prints the Top 5 most active users, from highest to lowest.

## How the Custom Sort Works

`custom_sort_by_likes()` implements a **Bubble Sort**: it repeatedly walks through the list of tweets, comparing each pair of neighboring tweets by their `Likes` value (converted to `int`), and swaps them if the left one has fewer likes than the right one. Each full pass "bubbles" the next-highest remaining value into place, so after enough passes the whole list is sorted from highest to lowest likes.
