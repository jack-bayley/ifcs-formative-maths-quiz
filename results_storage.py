# Results storage: saves each completed quiz to a CSV file.
# Kept separate from quiz_logic.py so each file has one job.

import csv  # csv.writer writes each result as one row
import os  # os.path.exists checks whether the file already exists
from datetime import datetime  # datetime.now gives the date of the quiz

from quiz_logic import calculate_percentage  # reuses the percentage calculation

# Column names written at the top of a new file
HEADER = ["Player", "Difficulty", "Score", "Total Questions", "Percentage", "Date"]


# Appends one row to the CSV file, creating the file first if it is missing
def save_results(name, difficulty, score, total, file_path="quiz_results.csv"):
    # Checked before opening, because append mode creates the file
    file_exists = os.path.exists(file_path)

    percentage = calculate_percentage(score, total)
    today = datetime.now().strftime("%d/%m/%Y")

    # "a" adds to the end so earlier results are kept
    with open(file_path, "a", newline="", encoding="utf-8") as results_file:
        writer = csv.writer(results_file)

        # The header is only written once, when the file is new
        if not file_exists:
            writer.writerow(HEADER)

        writer.writerow([name, difficulty, score, total, percentage, today])
