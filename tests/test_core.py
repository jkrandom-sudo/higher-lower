"""Tests for higher-lower core."""
import os
import random
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

import higher_lower as core


class TestDeck(unittest.TestCase):
    def test_new_deck_size(self):
        self.assertEqual(len(core.new_deck(random.Random(0))), 52)

    def test_new_deck_unique(self):
        deck = core.new_deck(random.Random(0))
        self.assertEqual(len(set(deck)), 52)

    def test_card_name_number(self):
        self.assertEqual(core.card_name((10, "♠")), "10♠")

    def test_card_name_face(self):
        self.assertEqual(core.card_name((14, "♥")), "A♥")


class TestCompare(unittest.TestCase):
    def test_higher(self):
        self.assertEqual(core.compare_cards((5, "♠"), (6, "♣")), "higher")

    def test_lower(self):
        self.assertEqual(core.compare_cards((9, "♠"), (6, "♣")), "lower")

    def test_same(self):
        self.assertEqual(core.compare_cards((9, "♠"), (9, "♣")), "same")

    def test_normalize_higher(self):
        self.assertEqual(core.normalize_guess("h"), "higher")
        self.assertEqual(core.normalize_guess("大"), "higher")

    def test_normalize_lower(self):
        self.assertEqual(core.normalize_guess("l"), "lower")
        self.assertEqual(core.normalize_guess("低"), "lower")

    def test_normalize_same(self):
        self.assertEqual(core.normalize_guess("s"), "same")
        self.assertEqual(core.normalize_guess("一样"), "same")

    def test_normalize_bad(self):
        self.assertIsNone(core.normalize_guess("bad"))

    def test_guess_correct(self):
        self.assertTrue(core.guess_correct("h", (2, "♠"), (3, "♠")))
        self.assertFalse(core.guess_correct("l", (2, "♠"), (3, "♠")))


class TestScoring(unittest.TestCase):
    def test_points_easy(self):
        self.assertEqual(core.points_for("easy", 1), 10)
        self.assertEqual(core.points_for("easy", 3), 16)

    def test_points_same_triples_base(self):
        self.assertEqual(core.points_for("easy", 1, same=True), 30)

    def test_points_unknown_difficulty(self):
        self.assertEqual(core.points_for("bad", 1), 15)

    def test_final_rating_win(self):
        self.assertEqual(core.final_rating(7, 10), "win")

    def test_final_rating_draw(self):
        self.assertEqual(core.final_rating(5, 10), "draw")

    def test_final_rating_loss(self):
        self.assertEqual(core.final_rating(4, 10), "loss")

    def test_final_rating_zero(self):
        self.assertEqual(core.final_rating(0, 0), "loss")


if __name__ == "__main__":
    unittest.main()
