"""Tests for Card and Deck (should pass as-is)."""

import unittest
from card import Card, Deck, Rank, Suit


class CardTest(unittest.TestCase):

    def test_number_card_value(self):
        card = Card(Rank.SEVEN, Suit.HEARTS)
        self.assertEqual(card.base_value, 7)

    def test_face_card_value(self):
        for rank in (Rank.JACK, Rank.QUEEN, Rank.KING):
            card = Card(rank, Suit.SPADES)
            self.assertEqual(card.base_value, 10)

    def test_ace_base_value(self):
        ace = Card(Rank.ACE, Suit.CLUBS)
        self.assertEqual(ace.base_value, 11)

    def test_ace_is_ace(self):
        self.assertTrue(Card(Rank.ACE, Suit.HEARTS).is_ace)
        self.assertFalse(Card(Rank.KING, Suit.HEARTS).is_ace)

    def test_card_str(self):
        card = Card(Rank.ACE, Suit.SPADES)
        self.assertIn("A", str(card))


class DeckTest(unittest.TestCase):

    def test_deck_has_52_cards(self):
        deck = Deck(shuffled=False)
        self.assertEqual(len(deck), 52)

    def test_deal_reduces_count(self):
        deck = Deck(shuffled=False)
        deck.deal()
        self.assertEqual(len(deck), 51)

    def test_deal_all_cards(self):
        deck = Deck(shuffled=False)
        cards = [deck.deal() for _ in range(52)]
        self.assertEqual(len(cards), 52)

    def test_deal_from_empty_raises(self):
        deck = Deck(shuffled=False)
        for _ in range(52):
            deck.deal()
        with self.assertRaises(RuntimeError):
            deck.deal()


if __name__ == "__main__":
    unittest.main()
