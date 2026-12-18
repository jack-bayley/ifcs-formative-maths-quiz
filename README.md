# Maths Quiz

A Streamlit maths quiz written in Python for the LCSCI4278A formative assessment (Intensive Foundations of Computer Science and Programming, Northeastern University London).

## 1. Project Introduction

The program asks the player 10 random maths questions, marks each answer, and shows a final score. The player chooses a difficulty level, and every completed quiz is saved to a CSV file. The purpose of the project is to practise core Python skills (functions, conditionals, loops, lists, dictionaries, validation, exception handling and file handling) in a small application that is easy to explain and test.

## 2. Features

The quiz has four screens: welcome, question, feedback and results. The welcome screen asks for a name and a difficulty, and will not start without a name. The question screen shows the player, difficulty, question number, score and a progress bar. The feedback screen says whether the answer was right and shows the updated score. The results screen shows the correct and incorrect counts, the final percentage, a performance message and a Play Again button.

Answers are validated, so empty text, letters and decimals produce a helpful message instead of an error. Negative whole numbers are accepted. Each question can only be scored once, and each finished quiz is saved to the CSV file once.

| Difficulty | Questions |
|---|---|
| Easy | Addition and subtraction, numbers 1 to 10 |
| Medium | Addition, subtraction and multiplication, numbers 1 to 50 |
| Hard | All four operations. Division uses numbers up to 144 and always gives a whole-number answer |

## 3. Technologies Used

The project uses Python 3.14.2, Streamlit for the web interface, the built-in `random` module to generate questions, and the built-in `csv` module to save results.

## 4. User Guide

Enter a name, choose a difficulty and press Start Quiz (Figure 1). Type a whole number for each question and press Submit Answer (Figure 2). The feedback screen shows whether the answer was correct (Figure 3). Press Next Question to continue. After question 10, the results screen shows the final score (Figure 4). Press Play Again to start over.

![Figure 1: Welcome screen](docs/screenshots/welcome.png)

*Figure 1: Welcome screen.*

![Figure 2: Question screen](docs/screenshots/quiz.png)

*Figure 2: Question screen.*

![Figure 3: Feedback screen](docs/screenshots/feedback.png)

*Figure 3: Feedback screen.*

![Figure 4: Results screen](docs/screenshots/results.png)

*Figure 4: Results screen.*

## 5. Technical Explanation

The code is split into three files, each with one job.

| File | Purpose |
|---|---|
| `app.py` | The Streamlit screens and button handling |
| `quiz_logic.py` | Question generation, validation, checking and scoring |
| `results_storage.py` | Saving results to `quiz_results.csv` |

`generate_question(difficulty)` looks up the allowed operations and number range in the `DIFFICULTY_SETTINGS` dictionary and returns a dictionary with the question text and the correct answer. For division it chooses the answer and divisor first and multiplies them to make the first number, so the result is always whole.

`validate_answer(answer_text)` removes spaces, rejects empty text, and uses `try` and `except ValueError` around `int()` to reject letters and decimals. It returns a pair: whether the input is valid, and either the number or an error message.

`check_answer`, `calculate_percentage` and `get_performance_message` compare the answer, work out the percentage (returning 0 if the total is 0), and choose a message with `if`, `elif` and `else`.

`reset_quiz()` returns a dictionary of starting values. `record_answer(state, is_correct)` adds a point only if the `submitted` flag is false, which stops one question being scored twice.

`save_results(...)` checks whether the CSV file exists, opens it in append mode, writes a header row only for a new file, and writes one row with the player, difficulty, score, total, percentage and date.

Streamlit runs the whole script again every time a button is pressed, so ordinary variables would be lost. The program stores the screen name, score, question number and questions in `st.session_state`, which survives between reruns. A `screen` value decides which of the four screen functions runs.

## 6. Testing

The tests are in `tests/test_quiz.py` and use `assert` statements.

Result of the final run: all 9 tests passed. Some tests check several behaviours, so the 9 tests cover every row in the table below.

| Test | Expected result | Result |
|---|---|---|
| Correct answer | Score increases | Passed |
| Incorrect answer | Score unchanged | Passed |
| Letters entered | Rejected with a message | Passed |
| Empty answer | Rejected with a message | Passed |
| Negative answer | Accepted | Passed |
| Easy, Medium and Hard | Correct operations and ranges | Passed |
| Division | Whole-number answer | Passed |
| Final percentage | 8 out of 10 gives 80, total of 0 does not crash | Passed |
| Restart | Score returns to zero | Passed |
| CSV saving | Header and one correct row written | Passed |
| Duplicate submission | Score counted once | Passed |


## 7. Conclusion

The project is a working maths quiz that uses functions, conditions, loops, lists, dictionaries, input validation, exception handling and file handling. It is split into separate files, has automated tests that were run successfully, and is documented so that each part can be explained.
