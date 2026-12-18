# Tests for the quiz functions.
# Run from the project folder with: python tests/test_quiz.py
# Each test uses assert, which stops the program with an error if the check is false.

import csv  # reads the saved results file back
import os  # deletes the temporary results file
import sys  # lets this file find quiz_logic.py in the folder above

# Adds the project folder to Python's search path so the imports below work
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import quiz_logic  # the quiz functions being tested
from results_storage import save_results  # the CSV function being tested


# A correct answer adds 1 to the score, a wrong answer adds nothing
def test_scoring():
    state = quiz_logic.reset_quiz()
    quiz_logic.record_answer(state, True)
    assert state["score"] == 1

    state = quiz_logic.reset_quiz()
    quiz_logic.record_answer(state, False)
    assert state["score"] == 0


# Answering the same question twice only counts once
def test_duplicate_submission_not_counted_twice():
    state = quiz_logic.reset_quiz()
    quiz_logic.record_answer(state, True)
    quiz_logic.record_answer(state, True)
    assert state["score"] == 1


# Letters and empty answers are rejected, negative numbers are accepted
def test_answer_validation():
    assert quiz_logic.validate_answer("abc")[0] is False
    assert quiz_logic.validate_answer("")[0] is False
    assert quiz_logic.validate_answer("-5") == (True, -5)


# Easy questions never contain multiplication or division
def test_easy_difficulty():
    for _ in range(50):
        text = quiz_logic.generate_question("Easy")["text"]
        assert "×" not in text
        assert "÷" not in text


# Medium questions never contain division
def test_medium_difficulty():
    for _ in range(50):
        text = quiz_logic.generate_question("Medium")["text"]
        assert "÷" not in text


# Hard division questions always have a whole-number answer
def test_division_gives_whole_number():
    for _ in range(200):
        question = quiz_logic.generate_question("Hard")
        if "÷" in question["text"]:
            # "What is 99 ÷ 11?" splits into words, so 99 is word 2 and 11 is word 4
            words = question["text"].split()
            first_number = int(words[2])
            second_number = int(words[4].replace("?", ""))
            assert first_number % second_number == 0


# 8 out of 10 is 80 percent
def test_percentage():
    assert quiz_logic.calculate_percentage(8, 10) == 80


# Restarting puts the score back to 0
def test_restart():
    state = quiz_logic.reset_quiz()
    state["score"] = 7
    state = quiz_logic.reset_quiz()
    assert state["score"] == 0


# A saved result appears in the CSV file under the header row
def test_csv_saving():
    save_results("Bayley", "Medium", 8, 10, "test_results.csv")

    results_file = open("test_results.csv", newline="", encoding="utf-8")
    rows = list(csv.reader(results_file))
    results_file.close()
    os.remove("test_results.csv")

    assert rows[0][0] == "Player"
    assert rows[1][:5] == ["Bayley", "Medium", "8", "10", "80"]


# Run every test. If a test fails, Python shows an error and stops
test_scoring()
test_duplicate_submission_not_counted_twice()
test_answer_validation()
test_easy_difficulty()
test_medium_difficulty()
test_division_gives_whole_number()
test_percentage()
test_restart()
test_csv_saving()
print("All 9 tests passed")
