"""
Quiz class for the Quiz Game Engine.
"""

import json
import logging
import os

from questions import Question, MultipleChoice, TrueFalse, FillInTheBlank
from exceptions import InvalidQuestionFormatError, EmptyQuizError

logger = logging.getLogger("QuizEngine")


class Quiz:
    """Manages a quiz session."""

    def __init__(self, questions=None):
        """
        Raises:
            EmptyQuizError: If no questions provided.
        """
        # TODO: Validate questions list is non-empty.
        # TODO: Assign questions, score=0, total=0.
        if not questions:
            raise EmptyQuizError()
        self.questions = questions
        self.score = 0
        self.total = 0

    @classmethod
    def from_file(cls, filepath):
        """
        Load questions from a JSON file and create a Quiz.
        See data/questions.json for the expected format.

        Raises:
            FileNotFoundError, InvalidQuestionFormatError
        """
        # TODO: Read JSON, loop entries, create correct subclass based on "type".
        # TODO: Handle malformed entries gracefully (skip and log).
        if not os.path.exists(filepath):
            raise FileNotFoundError(f"Question file not found: {filepath}")
        with open(filepath, "r") as f:
            data = json.load(f)
        questions = []
        for entry in data:
            try:
                qtype = entry.get("type")
                if qtype == "multiple_choice":
                    questions.append(MultipleChoice.from_dict(entry))
                elif qtype == "true_false":
                    questions.append(TrueFalse.from_dict(entry))
                elif qtype == "fill_in_the_blank":
                    questions.append(FillInTheBlank.from_dict(entry))
                else:
                    raise InvalidQuestionFormatError(f"Unknown question type: {qtype}")
            except (KeyError, ValueError) as e:
                logger.warning(f"Skipping invalid question entry: {e}")
        if not questions:
            raise EmptyQuizError("No valid questions found in the file.")
        return cls(questions)   

    def next_question(self):
        """Generator that yields questions one at a time."""
        # TODO: Use yield in a for loop.
        for question in self.questions:
            yield question

    def start(self):
        """Run the quiz interactively."""
        # TODO: Use next_question() generator.
        # TODO: For each: ask, check, give feedback, update score.
        # TODO: Display final score at the end.
        for question in self.next_question():
            print("\n" + "-" * 50)
            print(f"Question: {question.text}")
            if isinstance(question, MultipleChoice):
                for idx, option in enumerate(question.options):
                    print(f"{idx + 1}. {option}")
            elif isinstance(question, TrueFalse):
                print("1. True")
                print("2. False")
            answer = input("Your answer: ")
            if question.check_answer(answer):
                print("Correct!")
                self.score += 1
            else:
                print(f"Incorrect! The correct answer was: {question.answer}")
            self.total += 1
        print("\n" + "=" * 50)
        print(f"Quiz complete! Your final score: {self.score}/{self.total} ({self.score / self.total * 100:.2f}%)") 

    def get_score(self):
        return (self.score, self.total)
