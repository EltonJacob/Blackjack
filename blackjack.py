"""
Blackjack game logic.

BUG: calculate_score() doesn't handle Aces correctly.
     Fix it, then implement play_round() and is_blackjack().
"""

from typing import List, Callable
from card import Card, Deck, Rank


class BlackjackGame:
    """Manages a Blackjack round."""

    BUST_THRESHOLD = 21
    DEALER_HIT_THRESHOLD = 17

    def __init__(self, deck: Deck):
        self.deck = deck

    def calculate_score(self, hand: List[Card]) -> int:
        """
        Return the best Blackjack score for the given hand.

        Rules:
        - Number cards worth face value
        - J/Q/K worth 10
        - Aces worth 11, but reduced to 1 if hand would bust

        BUG: This implementation always counts Aces as 1 instead of
             first trying 11 and only reducing if needed.
        """
        total = 0
        aces = 0
        for card in hand:
            total += card.base_value
            if card.is_ace:
                aces += 1
        while total > self.BUST_THRESHOLD and aces > 0:
            total -= 10
            aces -= 1
        return total

    def is_bust(self, hand: List[Card]) -> bool:
        """Return True if the hand score exceeds 21."""
        return self.calculate_score(hand) > self.BUST_THRESHOLD

    def is_blackjack(self, hand: List[Card]) -> bool:
        """
        Return True if the hand is a natural blackjack:
        exactly 2 cards, one Ace and one 10-value card.

        TODO: implement this method.
        """
        if len(hand)!=2:
            return False
        has_ace = any(card.is_ace for card in hand)
        has_ten = any(card.base_value == 10 for card in hand)
        return has_ace and has_ten

    def play_round(
        self,
        player_strategy: Callable[[List[Card]], bool] = None,
    ) -> str:
        """
        Simulate a full round of Blackjack.

        Args:
            player_strategy: a function that takes the player's hand
                             and returns True to hit, False to stick.
                             Defaults to: hit if score <= 16.

        Returns:
            "player" if player wins, "dealer" if dealer wins, "tie" if tied.

        TODO: implement this method.
        Steps:
          1. Deal 2 cards to player, 2 to dealer
          2. Check for blackjacks
          3. Player plays (hit/stick via strategy)
          4. If player busts → dealer wins
          5. Dealer plays (hits on 16 or below)
          6. Compare scores
        """
        if player_strategy is None:
            player_strategy = self._default_player_strategy
        
        player_hand = [self.deck.deal(),self.deck.deal()]
        dealer_hand = [self.deck.deal(),self.deck.deal()]

        player_bj = self.is_blackjack(player_hand)
        dealer_bj = self.is_blackjack(dealer_hand)

        if player_bj and dealer_bj:
            return "tie"
        if player_bj:
            return "player"
        if dealer_bj:
            return "dealer"
        
        while player_strategy(player_hand):
            player_hand.append(self.deck.deal())
            if self.is_bust(player_hand):
                return "dealer"
        
        while self.calculate_score(dealer_hand)<self.DEALER_HIT_THRESHOLD:
            dealer_hand.append(self.deck.deal())
            if self.is_bust(dealer_hand):
                return "player"
        
        player_score = self.calculate_score(player_hand)
        dealer_score = self.calculate_score(dealer_hand)

        if player_score > dealer_score:
            return "player"
        elif dealer_score > player_score:
            return "dealer"
        else:
            return "tie"

    def _default_player_strategy(self, hand: List[Card]) -> bool:
        """Hit if score is 16 or below."""
        return self.calculate_score(hand) <= 16
