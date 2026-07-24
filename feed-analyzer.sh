#!/bin/bash
#
# feed-analyzer.sh
# Extracts the Username column from twitter_dataset.csv, counts how many
# times each username appears, and displays the Top 5 Most Active Users.
#
# Usage: ./feed-analyzer.sh twitter_dataset.csv

INPUT_FILE="$1"

if [ -z "$INPUT_FILE" ]; then
    echo "Usage: $0 <twitter_dataset.csv>"
    exit 1
fi

if [ ! -f "$INPUT_FILE" ]; then
    echo "Error: File '$INPUT_FILE' not found."
    exit 1
fi

echo "Top 5 Most Active Users:"
echo "-------------------------"

# The Text field can contain embedded newlines inside quotes, which would
# break a naive line-by-line cut/sort pipeline. We first flatten any
# newlines that occur inside quoted fields into spaces (classic awk trick:
# split the file on the quote character, and only touch the "inside quotes"
# fields, which are the even-numbered records when splitting on `"`).
awk -v RS='"' 'NR%2==0 {gsub(/\n/," ")} {printf "%s", $0}' "$INPUT_FILE" | \
    tail -n +2 | \
    cut -d',' -f2 | \
    sort | \
    uniq -c | \
    sort -rn | \
    head -5 | \
    awk '{printf "%d. %s - %s tweet(s)\n", NR, $2, $1}'
