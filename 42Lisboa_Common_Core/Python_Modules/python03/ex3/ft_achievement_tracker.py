#!/usr/bin/env python3

import random


def gen_player_achievements(achievements: list[str]) -> set[str]:
    player: list[str] = random.sample(achievements, k=random.randint(3, 7))
    return set(player)


if __name__ == "__main__":

    print("=== Achievement Tracker System ===\n")

    achievements = [
        "Boss Slayer",
        "Collector Supreme",
        "Crafting Genius",
        "First Steps",
        "Master Explorer",
        "Sharp Mind",
        "Speed Runner",
        "Strategist",
        "Survivor",
        "Treasure Hunter",
        "Unstoppable",
        "Untouchable",
        "World Savior",
        "Hidden Path Finder",
    ]

    Alice = gen_player_achievements(achievements)
    Bob = gen_player_achievements(achievements)
    Charlie = gen_player_achievements(achievements)
    Dylan = gen_player_achievements(achievements)

    print(f"Player Alice: {Alice}")
    print(f"Player Bob: {Bob}")
    print(f"Player Charlie: {Charlie}")
    print(f"Player Dylan: {Dylan}")

    print(f"\nAll distinct achievements: {Alice.union(Bob, Charlie, Dylan)}")
    print(f"\nCommon achievements: {Alice.intersection(Bob, Charlie, Dylan)}")

    print(f"\nOnly Alice has: {Alice.difference(Bob, Charlie, Dylan)}")
    print(f"Only Bob has: {Bob.difference(Alice, Charlie, Dylan)}")
    print(f"Only Charlie has: {Charlie.difference(Bob, Alice, Dylan)}")
    print(f"Only Dylan has: {Dylan.difference(Bob, Charlie, Alice)}")

    print(f"\nAlice is missing: {set(achievements).difference(Alice)}")
    print(f"Bob is missing: {set(achievements).difference(Bob)}")
    print(f"Charlie is missing: {set(achievements).difference(Charlie)}")
    print(f"Dylan is missing: {set(achievements).difference(Dylan)}")
