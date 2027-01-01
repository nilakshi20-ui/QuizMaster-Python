
import random
from pathlib import Path

# Load questions from the text file
def load_questions(path):
    questions = []

    try:
        with open(path, "r", encoding="utf-8") as file:
            for line_number, line in enumerate(file, start=1):

                line = line.strip()

                # Skip blank lines
                if not line:
                    continue

                # Skip incorrectly formatted lines
                if line.count("|") != 1:
                    print(f"Warning: Invalid line {line_number}")
                    continue

                question, answer = line.split("|", 1)

                # Support multiple accepted answers
                answers = [
                    a.strip().lower()
                    for a in answer.split(",")
                    if a.strip()
                ]

                if not question.strip() or not answers:
                    print(f"Warning: Invalid line {line_number}")
                    continue

                questions.append({
                    "question": question.strip(),
                    "answers": answers
                })

    except FileNotFoundError:
        print("Error: Questions file not found.")

    return questions

# Ask a question and check the answer
def ask_question(q):

    print(q["question"])

    user_answer = input("Your answer: ").strip().lower()

    if user_answer in q["answers"]:
        print("Correct!")
        return True

    else:
        print("Incorrect!")
        print("Correct answer:", ", ".join(q["answers"]))
        return False

# Select the number of questions
def select_question_count(total):

    while True:
        try:
            count = int(input(
                f"How many questions (1-{total})? "
            ))

            if 1 <= count <= total:
                return count

            print("Please enter a valid number.")

        except ValueError:
            print("Please enter a number only.")

# Display the final result
def show_result(score, total, wrong_questions):

    percentage = (score / total) * 100

    print("\n" + "=" * 45)
    print("              QUIZ RESULT")
    print("=" * 45)

    print(f"Total Questions : {total}")
    print(f"Correct Answers : {score}")
    print(f"Wrong Answers   : {total - score}")
    print(f"Final Score     : {score}/{total}")
    print(f"Percentage      : {percentage:.2f}%")

    if percentage == 100:
        print("Performance     : Excellent!")
    elif percentage >= 75:
        print("Performance     : Very Good!")
    elif percentage >= 50:
        print("Performance     : Good!")
    else:
        print("Performance     : Keep Practising!")

    if wrong_questions:

        print("\nQuestions to Review:")

        for index, q in enumerate(wrong_questions, start=1):

            print(f"\n{index}. {q['question']}")
            print("Correct answer:", ", ".join(q["answers"]))

    else:
        print("\nCongratulations! All answers are correct.")

    print("=" * 45)

# Main quiz game
def play_quiz(questions):

    random.shuffle(questions)

    total = select_question_count(len(questions))

    selected_questions = questions[:total]

    score = 0
    wrong_questions = []

    for index, q in enumerate(selected_questions, start=1):

        print(f"\nQuestion {index}/{total}")
        print("-" * 45)

        if ask_question(q):
            score += 1
        else:
            wrong_questions.append(q)

    show_result(score, total, wrong_questions)

# Main function
def main():

    print("=" * 45)
    print("          WELCOME TO QUIZMASTER")
    print("         Test Your Python Knowledge")
    print("=" * 45)

    path = Path(__file__).with_name("questions.txt")

    questions = load_questions(path)

    if not questions:
        print("No valid questions available.")
        return

    print(f"\n{len(questions)} questions loaded successfully!")

    while True:

        play_quiz(questions)

        while True:

            choice = input("\nPlay again? (y/n): ").strip().lower()

            if choice in ["y", "n"]:
                break

            print("Please enter y or n.")

        if choice == "n":
            print("\nThank you for playing QuizMaster!")
            break

if __name__ == "__main__":
    main()