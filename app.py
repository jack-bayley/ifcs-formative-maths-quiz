# Streamlit interface for the Maths Quiz.
# Shows four screens: welcome, quiz, feedback and results.

import streamlit as st  # builds the web page and stores state between clicks

import quiz_logic  # question generation, validation and scoring
from results_storage import save_results  # saves the final result to CSV


# Streamlit reruns this whole file on every click, so quiz data is kept in
# st.session_state. This sets the starting values only the first time
def set_up_state():
    if "screen" not in st.session_state:
        restart_quiz()


# Puts every quiz value back to its starting value (used by Play Again)
def restart_quiz():
    fresh_state = quiz_logic.reset_quiz()
    for key in fresh_state:
        st.session_state[key] = fresh_state[key]


# Creates the questions and moves to the quiz screen
def start_quiz():
    questions = []
    for _ in range(quiz_logic.TOTAL_QUESTIONS):
        questions.append(quiz_logic.generate_question(st.session_state["difficulty"]))

    st.session_state["questions"] = questions
    st.session_state["question_number"] = 0
    st.session_state["score"] = 0
    st.session_state["submitted"] = False
    st.session_state["result_saved"] = False
    st.session_state["screen"] = "quiz"


# Screen 1: name, difficulty and the Start Quiz button
def show_welcome_screen():
    st.title("Maths Quiz")
    st.write("Answer 10 maths questions and see how well you score. "
             "Enter your name and choose a difficulty to begin.")

    name = st.text_input("Player name")
    difficulty = st.selectbox("Difficulty", ["Easy", "Medium", "Hard"])
    st.write("Easy: addition and subtraction (1-10). "
             "Medium: adds multiplication (1-50). "
             "Hard: adds division and larger numbers.")

    if st.button("Start Quiz"):
        # Stops the quiz starting with an empty or blank name
        if name.strip() == "":
            st.error("Please enter your name to start the quiz.")
        else:
            st.session_state["name"] = name.strip()
            st.session_state["difficulty"] = difficulty
            start_quiz()
            st.rerun()


# Screen 2: shows one question and checks the submitted answer
def show_quiz_screen():
    number = st.session_state["question_number"]
    question = st.session_state["questions"][number]

    st.title("Maths Quiz")
    st.write("Player: " + st.session_state["name"])
    st.write("Difficulty: " + st.session_state["difficulty"])
    st.write("Score: " + str(st.session_state["score"]))
    st.progress(number / quiz_logic.TOTAL_QUESTIONS)

    st.subheader(f"Question {number + 1} of {quiz_logic.TOTAL_QUESTIONS}")
    st.write(question["text"])

    # The key includes the question number so each question gets an empty box
    answer_text = st.text_input("Answer", key=f"answer_{number}")

    if st.button("Submit Answer"):
        is_valid, result = quiz_logic.validate_answer(answer_text)

        if not is_valid:
            # result holds the error message when the answer is not valid
            st.error(result)
        else:
            is_correct = quiz_logic.check_answer(result, question["answer"])
            # record_answer ignores the click if this question was already scored
            quiz_logic.record_answer(st.session_state, is_correct)
            st.session_state["was_correct"] = is_correct
            st.session_state["correct_answer"] = question["answer"]
            st.session_state["screen"] = "feedback"
            st.rerun()


# Screen 3: tells the user if they were right, then moves on
def show_feedback_screen():
    number = st.session_state["question_number"]

    st.title("Maths Quiz")
    st.subheader(f"Question {number + 1} of {quiz_logic.TOTAL_QUESTIONS}")

    if st.session_state["was_correct"]:
        st.success("Correct! Well done.")
    else:
        st.error(f"Incorrect. The correct answer was {st.session_state['correct_answer']}.")

    st.write("Score: " + str(st.session_state["score"]))

    if st.button("Next Question"):
        st.session_state["question_number"] = number + 1
        st.session_state["submitted"] = False

        # After the last question the quiz is finished
        if st.session_state["question_number"] >= quiz_logic.TOTAL_QUESTIONS:
            st.session_state["screen"] = "results"
        else:
            st.session_state["screen"] = "quiz"
        st.rerun()


# Screen 4: final results, saved to CSV once, with a Play Again button
def show_results_screen():
    score = st.session_state["score"]
    total = quiz_logic.TOTAL_QUESTIONS
    percentage = quiz_logic.calculate_percentage(score, total)

    # result_saved stops the row being written again when the page reruns
    if not st.session_state["result_saved"]:
        try:
            save_results(st.session_state["name"], st.session_state["difficulty"], score, total)
            st.session_state["result_saved"] = True
        except OSError:
            st.warning("Your result could not be saved to the file, but your score is shown below.")

    st.title("Quiz Complete!")
    st.write("Player: " + st.session_state["name"])
    st.write("Difficulty: " + st.session_state["difficulty"])

    column_one, column_two, column_three = st.columns(3)
    column_one.metric("Correct Answers", score)
    column_two.metric("Incorrect Answers", total - score)
    column_three.metric("Final Score", str(percentage) + "%")

    st.progress(percentage / 100)
    st.write(quiz_logic.get_performance_message(percentage))

    if st.button("Play Again"):
        restart_quiz()
        st.rerun()


# Chooses which screen to show based on the stored screen name
def main():
    st.set_page_config(page_title="Maths Quiz")
    set_up_state()

    screen = st.session_state["screen"]
    if screen == "welcome":
        show_welcome_screen()
    elif screen == "quiz":
        show_quiz_screen()
    elif screen == "feedback":
        show_feedback_screen()
    else:
        show_results_screen()


main()
