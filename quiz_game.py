"""A simple command-line quiz game.

Scoring rules:
- Correct answer: +10 points
- Wrong answer: -5 points
- Invalid input: no penalty; the player is asked again
"""

QUESTIONS = [
    {
        "question": "Which programming language are we using to build this game?",
        "options": {
            "A": "Java",
            "B": "Python",
            "C": "C++",
            "D": "JavaScript",
        },
        "answer": "B",
    },
    {
        "question": "What is the brain of a computer called?",
        "options": {
            "A": "RAM",
            "B": "CPU",
            "C": "Hard Drive",
            "D": "Motherboard",
        },
        "answer": "B",
    },
    {
        "question": "What does HTML stand for?",
        "options": {
            "A": "Hyper Text Markup Language",
            "B": "High Text Markup Language",
            "C": "Hyper Text Market Language",
            "D": "High Text Market Language",
        },
        "answer": "A",
    },
    {
        "question": "What is the full form of CSS?",
        "options": {
            "A": "Cascading Style Sheets",
            "B": "Computer Style Sheets",
            "C": "Creative Style Sheets",
            "D": "Colorful Style Sheets",
        },
        "answer": "A",
    },
    {
        "question": "What is the full form of SQL?",
        "options": {
            "A": "Structured Query Language",
            "B": "Stylish Question Language",
            "C": "Stylesheet Query Language",
            "D": "Statement Question Language",
        },
        "answer": "A",
    },
]

CORRECT_POINTS = 10
WRONG_POINTS = 5
VALID_OPTIONS = ("A", "B", "C", "D")


def show_menu(player_name):
    """Display the main menu for the current player."""
    print("\n" + "=" * 40)
    print(f"        WELCOME, {player_name.upper()}!")
    print("              QUIZ GAME")
    print("=" * 40)
    print("1. Start Quiz")
    print("2. Instructions")
    print("3. Quit")
    print("=" * 40)


def show_instructions():
    """Explain the game rules."""
    print("\nHOW TO PLAY")
    print("- Answer each question by entering A, B, C or D.")
    print(f"- Each correct answer earns {CORRECT_POINTS} points.")
    print(f"- Each wrong answer loses {WRONG_POINTS} points.")
    print("- An invalid entry is not penalised; you can try again.")


def get_valid_answer():
    """Keep asking until the player enters A, B, C or D."""
    while True:
        answer = input("Your answer (A/B/C/D): ").strip().upper()
        if answer in VALID_OPTIONS:
            return answer
        print("Invalid answer. Please enter A, B, C or D.")


def ask_question(question_data, question_number):
    """Display one question and return True for a correct answer."""
    print(f"\nQ{question_number}. {question_data['question']}")

    for option, text in question_data["options"].items():
        print(f"{option}. {text}")

    answer = get_valid_answer()

    if answer == question_data["answer"]:
        print(f"Correct! You earned {CORRECT_POINTS} points.")
        return True

    correct_option = question_data["answer"]
    correct_text = question_data["options"][correct_option]
    print(f"Wrong answer. You lose {WRONG_POINTS} points.")
    print(f"Correct answer: {correct_option}. {correct_text}")
    return False


def show_result(player_name, correct_answers, wrong_answers):
    """Calculate and display the final quiz statistics."""
    total_questions = correct_answers + wrong_answers
    score = (correct_answers * CORRECT_POINTS) - (wrong_answers * WRONG_POINTS)
    percentage = (correct_answers / total_questions) * 100 if total_questions else 0

    print("\n" + "=" * 40)
    print("             QUIZ COMPLETED!")
    print("=" * 40)
    print(f"Player name:      {player_name}")
    print(f"Total questions:  {total_questions}")
    print(f"Correct answers:  {correct_answers}")
    print(f"Wrong answers:    {wrong_answers}")
    print(f"Accuracy:         {percentage:.1f}%")
    print(f"Final score:      {score} points")
    print("=" * 40)


def start_quiz(player_name):
    """Run the quiz and offer the player a chance to replay it."""
    while True:
        correct_answers = 0
        wrong_answers = 0

        print("\nYour quiz is getting ready...")
        print("Let's begin!")

        for number, question_data in enumerate(QUESTIONS, start=1):
            is_correct = ask_question(question_data, number)
            if is_correct:
                correct_answers += 1
            else:
                wrong_answers += 1

        show_result(player_name, correct_answers, wrong_answers)

        while True:
            replay = input("Would you like to play again? (Y/N): ").strip().upper()
            if replay in ("Y", "N"):
                break
            print("Please enter Y for yes or N for no.")

        if replay == "N":
            print("Returning to the main menu...")
            return


def main():
    """Start the game and manage the main menu."""
    player_name = input("Enter your name: ").strip()
    while not player_name:
        print("Name cannot be empty.")
        player_name = input("Enter your name: ").strip()

    while True:
        show_menu(player_name)
        choice = input("Enter your choice (1-3): ").strip()

        if choice == "1":
            start_quiz(player_name)
        elif choice == "2":
            show_instructions()
        elif choice == "3":
            print(f"Thanks for playing, {player_name}! See you next time.")
            break
        else:
            print("Invalid choice. Please choose 1, 2 or 3.")


if __name__ == "__main__":
    main()
