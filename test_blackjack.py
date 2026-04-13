"""
Tests for BlackjackGame.
Part 1: score tests fail until you fix calculate_score()
Part 2 & 3: implement play_round() and is_blackjack() then fill in stubs
"""

import unittest
from card import Card, Deck, Rank, Suit
from blackjack import BlackjackGame


def make_card(rank: Rank) -> Card:
    return Card(rank, Suit.HEARTS)


class ScoreTest(unittest.TestCase):
    """Part 1 — these fail until calculate_score() is fixed."""

    def setUp(self):
        self.game = BlackjackGame(Deck())

    def test_ace_king_is_21(self):
        hand = [make_card(Rank.ACE), make_card(Rank.KING)]
        self.assertEqual(self.game.calculate_score(hand), 21)

    def test_ace_five_seven_is_13(self):
        """Ace counts as 1 to avoid bust: 1 + 5 + 7 = 13"""
        hand = [make_card(Rank.ACE), make_card(Rank.FIVE), make_card(Rank.SEVEN)]
        self.assertEqual(self.game.calculate_score(hand), 13)

    def test_two_aces_nine_is_21(self):
        """First ace = 11, second = 1: 11 + 1 + 9 = 21"""
        hand = [make_card(Rank.ACE), make_card(Rank.ACE), make_card(Rank.NINE)]
        self.assertEqual(self.game.calculate_score(hand), 21)

    def test_no_aces(self):
        hand = [make_card(Rank.FIVE), make_card(Rank.SEVEN)]
        self.assertEqual(self.game.calculate_score(hand), 12)

    def test_bust_without_ace(self):
        hand = [make_card(Rank.KING), make_card(Rank.QUEEN), make_card(Rank.TWO)]
        self.assertEqual(self.game.calculate_score(hand), 22)
        self.assertTrue(self.game.is_bust(hand))

    def test_ace_prevents_bust(self):
        """With a bust hand, ace should reduce from 11 to 1."""
        hand = [make_card(Rank.ACE), make_card(Rank.KING), make_card(Rank.FIVE)]
        score = self.game.calculate_score(hand)
        self.assertEqual(score, 16)
        self.assertFalse(self.game.is_bust(hand))


class BlackjackDetectionTest(unittest.TestCase):
    """Part 3 — implement is_blackjack() first."""

    def setUp(self):
        self.game = BlackjackGame(Deck())

    def test_ace_king_is_blackjack(self):
        hand = [make_card(Rank.ACE), make_card(Rank.KING)]
        self.assertTrue(self.game.is_blackjack(hand))

    def test_ace_ten_is_blackjack(self):
        hand = [make_card(Rank.ACE), make_card(Rank.TEN)]
        self.assertTrue(self.game.is_blackjack(hand))

    def test_three_cards_not_blackjack(self):
        hand = [make_card(Rank.ACE), make_card(Rank.FIVE), make_card(Rank.FIVE)]
        self.assertFalse(self.game.is_blackjack(hand))

    def test_21_without_ace_not_blackjack(self):
        hand = [make_card(Rank.SEVEN), make_card(Rank.SEVEN), make_card(Rank.SEVEN)]
        self.assertFalse(self.game.is_blackjack(hand))


class PlayRoundTest(unittest.TestCase):
    """Part 2 — implement play_round() first."""

    def test_play_round_returns_valid_result(self):
        game = BlackjackGame(Deck())
        result = game.play_round()
        self.assertIn(result, ("player", "dealer", "tie"))

    def test_always_hit_strategy(self):
        """A strategy that always hits will likely bust."""
        game = BlackjackGame(Deck())
        results = []
        for _ in range(10):
            game2 = BlackjackGame(Deck())
            result = game2.play_round(player_strategy=lambda hand: True)
            results.append(result)
        # Should not raise — all results should be valid
        for r in results:
            self.assertIn(r, ("player", "dealer", "tie"))

    def test_always_stick_strategy(self):
        """A strategy that never hits."""
        game = BlackjackGame(Deck())
        result = game.play_round(player_strategy=lambda hand: False)
        self.assertIn(result, ("player", "dealer", "tie"))


if __name__ == "__main__":
    unittest.main()
