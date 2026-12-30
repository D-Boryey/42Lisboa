#!/usr/bin/env python3

import random


if __name__ == "__main__":
    print("=== Game Data Alchemist ===\n")

    players: list[str] = [
        "Rohan",
        "mia",
        "Toby",
        "leo",
        "Sofia",
        "Max",
        "eva",
        "Nico",
        "liam",
        "Zoe",
    ]
    print(f"Initial list of players: {players}\n")

    players_cap: list[str] = [player.capitalize() for player in players]
    print(f"New list with all names capitalized: {players_cap}\n")

    players_o_cap: list[str] = [
        player for player in players if player.capitalize() == player
    ]
    print(f"New list of capitalized names only: {players_o_cap}\n")

    players_w_val: dict[str, int] = {
        player: random.randint(0, 1000) for player in players_cap
    }
    print(f"Score dict: {players_w_val}\n")

    average = round((sum(players_w_val[val] for val
                    in players_w_val) / len(players_w_val)), 2)
    print(f"Score average is: {average}\n")
    player_abv_avg: dict[str, int] = {
        player: players_w_val[player] for player in
        players_w_val if players_w_val[player] > average
    }
    print(f"High scores: {player_abv_avg}")
