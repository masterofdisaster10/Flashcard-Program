import csv
import sys
import random
import os

FILE = "flashcards.csv"
FIELDS = ["front", "back", "tag", "score"]


def main():
    create_file_if_missing()

    print("Hello, Welcome to our program!\n")
    print("Please answer with only one word: flashcard or revise")
    print("If you want to exit, simply type 'exit' at any time\n")

    while True:
        choice = intro()
        if choice == "flashcard":
            make_flashcards()
        elif choice == "revise":
            revise_flashcards()


def get_input(prompt=""):
    value = input(prompt).strip().lower()
    if value == "exit":
        sys.exit()
    return value


def intro():
    while True:
        choice = get_input("Do you want to create a Flashcard or Revise your cards? ")
        if choice in ["flashcard", "revise"]:
            return choice
        print("Please answer with either 'flashcard' or 'revise'\n")


def create_file_if_missing():
    if not os.path.exists(FILE):
        with open(FILE, "w", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDS)
            writer.writeheader()


def make_flashcards():
    print("\nYour Flashcards will be saved in CSV format")
    print('Use "Ctrl+D" to return to the main menu')
    print('Type "r" to change the subject\n')

    while True:
        try:
            tag = get_input("What is the subject tag? ")
            if tag == "r":
                continue

            while True:
                front = get_input("Front: ")
                if front == "r":
                    break

                back = get_input("Back: ")
                if back == "r":
                    break

                with open(FILE, "a", newline="") as file:
                    writer = csv.DictWriter(file, fieldnames=FIELDS)
                    writer.writerow({
                        "front": front,
                        "back": back,
                        "tag": tag,
                        "score": 0
                    })

                print("Flashcard saved successfully\n")

        except EOFError:
            print()
            return


def revise_flashcards():
    print('\nUse "Ctrl+D" to return to the main menu')
    print('Type "r" to change the subject\n')

    while True:
        try:
            subject = get_input("Which subject do you want to revise? ")
            if subject == "r":
                continue

            all_cards = []
            questions = []

            with open(FILE) as file:
                reader = csv.DictReader(file)
                for row in reader:
                    row["score"] = int(row["score"])
                    all_cards.append(row)
                    if row["tag"] == subject:
                        questions.append(row)

            if not questions:
                print("No flashcards found for this subject\n")
                continue

            print('Type "r" to change the subject anytime\n')

            while True:
                card = random.choices(
                    questions,
                    weights=[max(c["score"] + 10, 1) for c in questions],
                    k=1
                )[0]

                print(card["front"])
                answer = get_input("> ")

                if answer == "r":
                    break

                if answer != card["back"]:
                    card["score"] += 5
                    print("Incorrect")
                    print(f"Answer: {card['back']}\n")
                else:
                    card["score"] = max(card["score"] - 5, 0)
                    print("Correct!\n")

                save_progress(all_cards)

        except EOFError:
            print()
            return


def save_progress(cards):
    with open(FILE, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        for card in cards:
            writer.writerow(card)


if __name__ == "__main__":
    main()
