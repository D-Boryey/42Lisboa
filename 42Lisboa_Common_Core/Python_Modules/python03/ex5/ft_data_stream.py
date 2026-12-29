#!/usr/bin/env python3
# next() range() len() print() typing.Generator random.*
import random
import typing


def gen_event() -> typing.Generator[str, str]:
    players: list = {
        "Aria",
        "Borin",
        "Cyra",
        "Dax",
        "Elowen",
        "Finn",
        "Gwen",
        "Hugo",
        "Iris",
        "Jax",
    }
    actions: list = {
        "attack",
        "defend",
        "cast",
        "drink",
        "heal",
        "dodge",
        "loot",
        "open",
        "equip",
        "run",
    }
    for action in range(1000):
        yield random()
