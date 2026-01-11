# Flashcards Revision Program

## Video Demo

https://www.youtube.com/watch?v=ftnb3sW0dh4

## Description

This project is a command-line Flashcards program written in Python. It
allows users to create flashcards and revise them later using a simple
spaced-repetition--style scoring system. Flashcards are stored
persistently in a CSV file so progress is saved between sessions.

The program was designed for interactive studying and supports subjects
(tags), repeated revision, and weighted random question selection based
on user performance.

The user can type **exit** at any point in the program to immediately
terminate execution.

## Features

-   Create flashcards with a front, back, and subject tag
-   Revise flashcards by subject
-   Weighted random selection (cards answered incorrectly appear more
    often)
-   Persistent storage using CSV files
-   Global exit support (type `exit` anywhere)
-   Keyboard interrupt support (`Ctrl+D`)
-   Simple and intuitive command-line interface

## How the Program Works

When the program starts, the user is prompted to choose between two
modes:

-   `flashcard`: create new flashcards
-   `revise`: review existing flashcards

### Creating Flashcards

The user is asked to: 1. Enter a subject tag 2. Enter the front of the
flashcard 3. Enter the back of the flashcard

Each flashcard is saved in a CSV file with an associated score. The
score is used later during revision.

The following instructions are displayed exactly as written in the
program:

-   Flashcards are saved in CSV format
-   `Ctrl+D` returns to the main menu
-   Typing `r` allows the user to change the subject

### Revising Flashcards

When revising: - The user selects a subject - A flashcard is randomly
chosen using weighted probability - Incorrect answers increase the
card's score - Correct answers decrease the card's score - Cards with
higher scores appear more frequently

This approach simulates basic spaced repetition.

## Files Included

-   `project.py` -- main application file
-   `test_project.py` -- test file using pytest
-   `flashcards.csv` -- created automatically to store flashcards
-   `README.md` -- project documentation

## Testing
This project includes a test file written using **pytest** to verify core functionality.

The tests cover:
- Automatic CSV file creation and correct header writing
- Validation of user choices in the intro menu (`flashcard` and `revise`)
- Verification that typing `exit` terminates the program correctly

User input is simulated using pytest’s `monkeypatch` feature.

To run the tests:
```bash
pytest test_project.py
```

## Design Decisions

-   CSV was chosen for simplicity and readability
-   Scores are adjusted incrementally to influence repetition
-   A helper input function ensures `exit` works globally
-   Built-in Python libraries were used exclusively

## Author

Mohammed Elymanai
