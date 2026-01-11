import os
import pytest
from project import create_file_if_missing, intro, FILE

# Test 1: Check if the file creation logic works
def test_create_file_if_missing():
    # Remove file if it exists to start fresh
    if os.path.exists(FILE):
        os.remove(FILE)

    create_file_if_missing()
    assert os.path.exists(FILE)

    # Check if header was written
    with open(FILE, "r") as f:
        header = f.readline().strip()
        assert header == "front,back,tag,score"

# Test 2: Test intro logic using monkeypatch to simulate user input
def test_intro_flashcard(monkeypatch):
    # This simulates the user typing 'flashcard'
    monkeypatch.setattr('builtins.input', lambda _: "flashcard")
    assert intro() == "flashcard"

# Test 3: Test intro logic for 'revise'
def test_intro_revise(monkeypatch):
    # This simulates the user typing 'revise'
    monkeypatch.setattr('builtins.input', lambda _: "revise")
    assert intro() == "revise"

# Test 4: Test exit logic (Optional but good for CS50P)
def test_get_input_exit(monkeypatch):
    from project import get_input
    monkeypatch.setattr('builtins.input', lambda _: "exit")
    with pytest.raises(SystemExit):
        get_input()
