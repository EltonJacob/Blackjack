"""Card and Deck classes — complete and working."""

import random
from enum import Enum
from typing import List


class Suit(Enum):
    HEARTS = "♥"
    DIAMONDS = "♦"
    CLUBS = "♣"
    SPADES = "♠"


class Rank(Enum):
    TWO = "2"
    THREE = "3"
    FOUR = "4"
    FIVE = "5"
    SIX = "6"
    SEVEN = "7"
    EIGHT = "8"
    NINE = "9"
    TEN = "10"
    JACK = "J"
    QUEEN = "Q"
    KING = "K"
    ACE = "A"


class Card:
    """Represents a single playing card."""

    def __init__(self, rank: Rank, suit: Suit):
        self.rank = rank
        self.suit = suit

    @property
    def base_value(self) -> int:
        """
        The base numeric value of this card.
        Aces return 11 here; the scoring logic must handle the
        11→1 reduction when the hand busts.
        """
        if self.rank in (Rank.JACK, Rank.QUEEN, Rank.KING):
            return 10
        if self.rank == Rank.ACE:
            return 11
        return int(self.rank.value)

    @property
    def is_ace(self) -> bool:
        return self.rank == Rank.ACE

    def __str__(self) -> str:
        return f"{self.rank.value}{self.suit.value}"

    def __repr__(self) -> str:
        return f"Card({self.rank.value}, {self.suit.value})"


class Deck:
    """A standard 52-card deck."""

    def __init__(self, shuffled: bool = True):
        self._cards: List[Card] = [
            Card(rank, suit)
            for suit in Suit
            for rank in Rank
        ]
        if shuffled:
            random.shuffle(self._cards)

    def deal(self) -> Card:
        """Remove and return the top card."""
        if not self._cards:
            raise RuntimeError("Deck is empty")
        return self._cards.pop()

    def cards_remaining(self) -> int:
        return len(self._cards)

    def __len__(self) -> int:
        return len(self._cards)
