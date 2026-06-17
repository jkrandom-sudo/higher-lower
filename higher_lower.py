"""Core logic for Higher Lower."""
import random

SUITS = ("♠", "♥", "♦", "♣")
RANKS = tuple(range(2, 15))
RANK_NAMES = {11: "J", 12: "Q", 13: "K", 14: "A"}
DIFFICULTY_ROUNDS = {"easy": 8, "normal": 10, "hard": 12}
DIFFICULTY_POINTS = {"easy": 10, "normal": 15, "hard": 20}


def new_deck(rng=None):
    rng = rng or random
    deck = [(rank, suit) for suit in SUITS for rank in RANKS]
    rng.shuffle(deck)
    return deck


def card_name(card):
    rank, suit = card
    return f"{RANK_NAMES.get(rank, str(rank))}{suit}"


def compare_cards(current, nxt):
    if nxt[0] > current[0]:
        return "higher"
    if nxt[0] < current[0]:
        return "lower"
    return "same"


def normalize_guess(text):
    text = text.strip().lower()
    if text in ("h", "high", "higher", "大", "高"):
        return "higher"
    if text in ("l", "low", "lower", "小", "低"):
        return "lower"
    if text in ("s", "same", "equal", "平", "一样"):
        return "same"
    return None


def guess_correct(guess, current, nxt):
    return normalize_guess(guess) == compare_cards(current, nxt)


def points_for(difficulty, streak, same=False):
    base = DIFFICULTY_POINTS.get(difficulty, DIFFICULTY_POINTS["normal"])
    bonus = max(0, streak - 1) * 3
    if same:
        base *= 3
    return base + bonus


def final_rating(correct, rounds):
    if rounds <= 0:
        return "loss"
    ratio = correct / rounds
    if ratio >= 0.7:
        return "win"
    if ratio >= 0.5:
        return "draw"
    return "loss"
