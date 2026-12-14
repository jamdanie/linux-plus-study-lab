"""Practice the Linux+ Anki deck in a terminal with Python 3.9+."""
import argparse
from collections import Counter
from dataclasses import dataclass
from html import unescape
from pathlib import Path
import random

DECK = Path(__file__).with_name("linux-plus.tsv")


@dataclass
class Card:
    identifier: str
    front: str
    back: str
    answer: str
    tags: list


def read_deck(path=DECK):
    cards = []
    counts = Counter()
    seen = set()
    for number, row in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not row or row.startswith("#"):
            continue
        fields = row.split("\t")
        if len(fields) != 3:
            raise ValueError(f"Line {number} needs front, back and tags")
        front, back, tags = fields
        tags = tags.split()
        if not tags or "linux_plus" not in tags or front in seen:
            raise ValueError(f"Check tags or duplicate question on line {number}")
        seen.add(front)
        choices = front.split("<br>")[1:4]
        key = back.split("<br>")[0].removeprefix("Correct: ")
        if len(choices) != 3 or any(not choice.startswith(letter + ". ")
                                    for choice, letter in zip(choices, "ABC")):
            raise ValueError(f"Check choices on line {number}")
        if key not in choices or "<br>" not in back:
            raise ValueError(f"Check answer and explanation on line {number}")
        topic = tags[0]
        counts[topic] += 1
        identifier = f"{topic}-{counts[topic]:02}"
        cards.append(Card(identifier, front, back, key[0], tags))
    if not cards:
        raise ValueError("No questions found")
    return cards


def display(field):
    return unescape(field.replace("<br>", "\n"))


def play(cards, label):
    missed = []
    for card in cards:
        print(f"\n[{card.identifier}] {display(card.front)}")
        choice = input("A, B or C? ").strip().upper()
        while choice not in ("A", "B", "C"):
            choice = input("Type one letter, A, B or C. ").strip().upper()
        if choice != card.answer:
            missed.append(card)
            print("Review this one.")
        else:
            print("Correct.")
        print(display(card.back))
    print(f"\n{label} score: {len(cards) - len(missed)}/{len(cards)}")
    if missed:
        identifiers = " ".join(card.identifier for card in missed)
        print("Missed IDs:", identifiers)
        print("Replay from the repository root: python3 review/quiz.py --ids", identifiers)
        print("Review tags:", " ".join(sorted({card.tags[0] for card in missed})))
    return missed


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    selection = parser.add_mutually_exclusive_group()
    selection.add_argument("--topic", help="one Anki tag")
    selection.add_argument("--ids", nargs="+", help="specific question IDs")
    selection.add_argument("--list", action="store_true", help="show tags and counts")
    parser.add_argument("--count", type=int, help="limit the first round (default 5 for mixed practice)")
    parser.add_argument("--seed", type=int, help="repeat the shuffle")
    args = parser.parse_args()
    cards = read_deck()
    if args.list:
        for tag, count in sorted(Counter(t for card in cards for t in card.tags).items()):
            print(tag, count)
        return
    if args.ids:
        lookup = {card.identifier: card for card in cards}
        unknown = sorted(set(args.ids) - lookup.keys())
        if unknown:
            parser.error("Unknown IDs: " + " ".join(unknown))
        cards = [lookup[key] for key in dict.fromkeys(args.ids)]
    else:
        if args.topic:
            cards = [card for card in cards if args.topic in card.tags]
            if not cards:
                parser.error("Unknown tag. Use --list to find one.")
        random.Random(args.seed).shuffle(cards)
    limit = args.count
    if limit is None:
        limit = len(cards) if args.topic or args.ids else 5
    if limit < 1:
        parser.error("--count must be positive")
    missed = play(cards[:limit], "First round")
    if missed and input("Retry just the misses? [y/N] ").strip().lower() in ("y", "yes"):
        play(missed, "Retry")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nPractice stopped.")
