from models import Deck, QuizSession
from storage import load_decks, add_result, get_stats


def main():
    name = input("Enter your player name: ").strip()
    if not name:
        name = "Guest"

    raw_decks = load_decks()
    decks = []

    for data in raw_decks:
        decks.append(Deck(data["name"], data["questions"]))

    while True:
        print("\\n===== QuizCraft =====")
        print("1. Choose Deck and Play")
        print("2. View My Stats")
        print("3. Quit")

        choice = input("Enter your choice: ")

        if choice == "1":
            print("\\nAvailable Decks:")
            for i, deck in enumerate(decks, 1):
                print(f"{i}. {deck.name}")

            deck_choice = input("Choose a deck number: ")

            if deck_choice.isdigit():
                index = int(deck_choice) - 1

                if 0 <= index < len(decks):
                    selected_deck = decks[index]
                    session = QuizSession(selected_deck)
                    result = session.run()
                    add_result(name, result)
                    print("Progress saved successfully!")
                else:
                    print("Invalid deck number!")
            else:
                print("Please enter a valid number!")

        elif choice == "2":
            stats = get_stats(name)
            print("\\n===== My Statistics =====")

            if not stats:
                print("No quiz attempts yet.")
            else:
                for deck, data in stats.items():
                    print("\\nDeck:", deck)
                    print("Attempts:", data["attempts"])
                    print("Best Score:", f'{data["best_score"]}/{data["total"]}')

        elif choice == "3":
            print("Thank you for playing QuizCraft!")
            break
        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()
