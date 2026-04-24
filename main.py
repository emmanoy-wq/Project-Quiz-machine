"""
Project 3: Quiz Game Engine
Entry point. Run with: python main.py
"""

import logging
import os

from quiz import Quiz
from scoreboard import ScoreBoard
from exceptions import EmptyQuizError, InvalidQuestionFormatError

# TODO: Configure logging (console INFO + file DEBUG)
logger = logging.getLogger("QuizEngine")


def display_menu():
    print("\n" + "=" * 50)
    print("   Quiz Game Engine")
    print("=" * 50)
    print("1. Start a new quiz")
    print("2. View scoreboard")
    print("3. View top scores")
    print("4. Save and exit")
    print("=" * 50)


def main():
    scoreboard = ScoreBoard()

    while True:
        display_menu()
        choice = input("\nEnter your choice (1-4): ").strip()

        if choice == "1":
            # TODO: Prompt for name and questions file path.
            name = input("\nEnter your name: ").strip()
            filepath = input("Enter questions file path (e.g. data/questions.json): ").strip()
            # TODO: Load quiz with Quiz.from_file(), run with .start().
            try:
                quiz = Quiz.from_file(filepath)
                quiz.start()
                score, total = quiz.get_score()
                print(f"\n{name}, your final score is {score}/{total}.")
                # TODO: Record score in scoreboard.
                scoreboard.add_score(name, score, total)
            except (EmptyQuizError, InvalidQuestionFormatError) as e:
                print(f"\nError: {e}")
        elif choice == "2":
            # TODO: Display scoreboard.
            scoreboard.display()
            
        elif choice == "3":
            # TODO: Prompt for N, display top N.
            try:
                n = int(input("\nEnter number of top scores to display: ").strip())
                top_scores = scoreboard.top_n(n)
                print(f"\nTop {n} Scores:")
                for idx, entry in enumerate(top_scores, start=1):
                    print(f"{idx}. {entry['player']} - {entry['score']}/{entry['total']} ({entry['percentage']:.2f}%) on {entry['date']}")
            except ValueError:
                print("\nInvalid input. Please enter a valid number.")
        elif choice == "4":
            scoreboard.save()
            print("\nScores saved. Goodbye!")
            break
        else:
            print("\nInvalid choice. Please enter a number between 1 and 4.")


if __name__ == "__main__":
    main()
