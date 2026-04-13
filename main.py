"""Demo runner for the Blackjack game."""

from card import Card, Deck, Rank, Suit
from blackjack import BlackjackGame


def show_hand(label: str, hand) -> None:
    cards_str = "  ".join(str(c) for c in hand)
    print(f"  {label}: {cards_str}")


def main():
    print("=== Blackjack Demo ===\n")

    # Score tests
    game = BlackjackGame(Deck())
    ace = Card(Rank.ACE, Suit.SPADES)
    king = Card(Rank.KING, Suit.HEARTS)
    five = Card(Rank.FIVE, Suit.CLUBS)
    seven = Card(Rank.SEVEN, Suit.DIAMONDS)

    test_hands = [
        ([ace, king], 21, "Ace + King = 21"),
        ([ace, five, seven], 13, "Ace + 5 + 7 = 13 (Ace as 1)"),
        ([ace, ace, nine], None, "Ace + Ace + 9 = 21"),
        ([five, seven], 12, "5 + 7 = 12"),
    ]

    try:
        nine = Card(Rank.NINE, Suit.HEARTS)
        test_hands_fixed = [
            ([ace, king], 21, "Ace + King = 21"),
            ([ace, five, seven], 13, "Ace + 5 + 7 = 13 (Ace as 1)"),
            ([ace, ace, nine], 21, "Ace + Ace + 9 = 21"),
            ([five, seven], 12, "5 + 7 = 12"),
        ]

        print("Score tests:")
        for hand, expected, desc in test_hands_fixed:
            score = game.calculate_score(hand)
            status = "✓" if score == expected else f"✗ (got {score}, expected {expected})"
            print(f"  {status} {desc}")
    except Exception as e:
        print(f"Error: {e}")

    print("\nPlaying a round...")
    fresh_game = BlackjackGame(Deck())
    result = fresh_game.play_round()
    if result:
        print(f"  Result: {result.upper()} wins!")
    else:
        print("  play_round() not yet implemented")


if __name__ == "__main__":
    main()
