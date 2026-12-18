# Quiz logic: question generation, validation and scoring.
# Contains no Streamlit code, so it can be tested on its own.

import random  # random.choice and random.randint generate the questions

# Stored once so the interface and tests use the same quiz length
TOTAL_QUESTIONS = 10

# One dictionary per difficulty means it can be easily adjusted as to what operators are in each difficulty
DIFFICULTY_SETTINGS = {
    "Easy": {"operations": ["+", "-"], "min": 1, "max": 10},
    "Medium": {"operations": ["+", "-", "*"], "min": 1, "max": 50},
    "Hard": {"operations": ["+", "-", "*", "/"], "min": 1, "max": 100},
}


# Returns a dictionary holding the question text and its correct answer
def generate_question(difficulty):
    # Look up the allowed operations and number range for this difficulty
    settings = DIFFICULTY_SETTINGS[difficulty]
    operation = random.choice(settings["operations"])

    if operation == "/":
        # Build the question backwards (answer x divisor) 
        # Therefore always a whole number. Divisor of 1 is excluded as too difficult for mental arithmetic.
        divisor = random.randint(2, 12)
        answer = random.randint(2, 12)
        first_number = divisor * answer
        second_number = divisor
    else:
        # Both numbers come from the range set for the difficulty
        first_number = random.randint(settings["min"], settings["max"])
        second_number = random.randint(settings["min"], settings["max"])
        # Subtraction can give a negative answer, which is allowed
        if operation == "+":
            answer = first_number + second_number
        elif operation == "-":
            answer = first_number - second_number
        else:
            answer = first_number * second_number

    # Python uses * and / but a maths question reads better with × and ÷.
    # .get falls back to the original symbol for + and -
    symbols = {"*": "×", "/": "÷"}
    symbol = symbols.get(operation, operation)

    text = f"What is {first_number} {symbol} {second_number}?"
    return {"text": text, "answer": answer}


# Returns (True, number) for valid input or (False, message) for invalid input
def validate_answer(answer_text):
    # Remove spaces so " 5 " is treated as 5
    cleaned_text = answer_text.strip()

    # An empty answer cannot be converted to a number
    if cleaned_text == "":
        return False, "Please type an answer before submitting."

    # int() accepts negatives such as "-5" but rejects letters and decimals
    try:
        number = int(cleaned_text)
    except ValueError:
        return False, "Please enter a whole number, such as 12 or -3."

    return True, number


# Returns True when the user's answer matches the correct answer
def check_answer(user_answer, correct_answer):
    return user_answer == correct_answer


# Returns the score as a whole-number percentage
def calculate_percentage(score, total):
    # A total of 0 would cause a division by zero error
    if total == 0:
        return 0
    return round(score / total * 100)


# Returns a short message matching the final percentage
def get_performance_message(percentage):
    # Conditions run from highest to lowest so the first match is the right band
    if percentage >= 90:
        return "Excellent work!"
    elif percentage >= 70:
        return "Great job, you know your maths."
    elif percentage >= 50:
        return "Good effort, keep practising."
    else:
        return "Keep going, practice will help you improve."


# Returns a fresh quiz state dictionary, used at the start and for Play Again
def reset_quiz():
    return {
        "screen": "welcome",
        "name": "",
        "difficulty": "Easy",
        "questions": [],
        "question_number": 0,
        "score": 0,
        "submitted": False,
        "was_correct": False,
        "correct_answer": 0,
        "result_saved": False,
    }


# Adds one point for a correct answer, but only once per question.
# Returns True if the answer was counted
def record_answer(state, is_correct):
    # The submitted flag stops a repeated click scoring the same question twice
    if state["submitted"]:
        return False

    state["submitted"] = True
    if is_correct:
        state["score"] = state["score"] + 1
    return True
