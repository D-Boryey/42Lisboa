#!/usr/bin/env python3

import random
import typing


Event = tuple[str, str]


def gen_event() -> typing.Generator[Event, None, None]:
    players: list[str] = [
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
    ]
    actions: list[str] = [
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
    ]
    while True:
        yield random.choice(players), random.choice(actions)


def consume_event(events: list[Event]) -> typing.Generator[Event, None, None]:
    while events:
        yield events.pop(random.randrange(len(events)))


if __name__ == "__main__":
    print("=== Game Data Stream Processor ===")

    event_stream = gen_event()
    for event_num in range(1000):
        player, action = next(event_stream)
        print(f"Event {event_num}: Player {player} did action {action}")

    events = [next(event_stream) for _ in range(10)]
    print(f"Built list of 10 events: {events}")
    for event in consume_event(events):
        print(f"Got event from list: {event}")
        print(f"Remains in list: {events}")
