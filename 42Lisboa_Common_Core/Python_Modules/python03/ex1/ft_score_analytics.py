#!/usr/bin/env python3

import sys

if __name__ == "__main__":
    print("=== Player Score Analytics ===")
    scores: list[int] = []
    total = 0
    average = 0
    for arg in sys.argv[1:]:
        try:
            scores = scores + [(int(arg))]
            total = total + int(arg)
        except ValueError:
            print(f"Invalid parameter: '{arg}'")
    if len(scores) == 0:
        print("No scores provided. Usage: python3 "
              "ft_score_analytics.py <score1> <score2> ...")
    else:
        players = len(scores)
        print(f"Scores processed: {scores}")
        print(f"Total players: {players}")
        print(f"Total score: {total}")
        print(f"Average score: {total / players}")
        print(f"High score: {max(scores)}")
        print(f"Low score: {min(scores)}")
        print(f"Score range: {max(scores) - min(scores)}")
