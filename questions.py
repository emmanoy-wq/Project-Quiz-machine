"""
Question classes for the Quiz Game Engine.
Base class and subclasses: MultipleChoice, TrueFalse, FillInTheBlank.
"""

import logging
from exceptions import InvalidQuestionFormatError

logger = logging.getLogger("QuizEngine")


class Question:
    """Base class for all question types."""

    VALID_DIFFICULTIES = ("easy", "medium", "hard")

    def __init__(self, text, answer, difficulty="medium"):
        self.text = text
        self.answer = answer.lower
        self.difficulty = difficulty

        """
        Raises:
            InvalidQuestionFormatError: If text/answer empty or difficulty invalid.
        """
        # TODO: Validate text and answer are non-empty.
        # TODO: Validate difficulty.
        # TODO: Store answer as lowercase for comparison.
        if not text or not answer:
            raise InvalidQuestionFormatError("Question text and answer cannot be empty.")
        if difficulty not in self.VALID_DIFFICULTIES:
            raise InvalidQuestionFormatError(f"Difficulty must be one of {self.VALID_DIFFICULTIES}.")

    def ask(self):
        """Display the question and return user response."""
        return ("[{}] {}".format(self.difficulty.lower(), self.text))
        # TODO: Print question, return input().

        

    def check_answer(self, response):
        """Return True if response matches the correct answer (case-insensitive)."""
        # TODO: Compare response.strip().lower() to self.answer.
        try:
            return response.strip().lower() == self.answer
        except Exception as e:
            logger.error(f"Error checking answer: {e}")
            return False
        

    def __str__(self):
        return f"[{self.difficulty.upper()}] {self.text}"

    def to_dict(self):
        return{
            "type": "base",
            "text": self.text,
            "answer": self.answer,
            "difficulty": self.difficulty
        }
        # TODO: Return dict with type, text, answer, difficulty.
        

class MultipleChoice(Question):
    """A multiple-choice question with lettered options."""

    def __init__(self, text, answer, options, difficulty="medium"):
        super().__init__(text, answer, difficulty)
        # TODO: Validate options is a list with at least 2 items.
        if not isinstance(options, list) or len(options) < 2:
            raise InvalidQuestionFormatError("Multiple choice questions must have at least 2 options.")

        self.options = options

    def ask(self):
        """Display question with options."""
        # TODO: Print question and each option, return chosen letter.
        print(f"[{self.difficulty.upper()}] {self.text}")
        for idx, option in enumerate(self.options):
            print(f"{chr(65 + idx)}. {option}")
        return input("Your answer (A, B, C...): ").strip().upper()

    def to_dict(self):
        # TODO: Add "type": "multiple_choice" and options.
        return {
            "type": "multiple_choice",
            "text": self.text,
            "answer": self.answer,
            "difficulty": self.difficulty,
            "options": self.options
        }

class TrueFalse(Question):
    """A True/False question."""

    def __init__(self, text, answer, difficulty="medium"):
        # TODO: Validate answer is "true" or "false" before super().__init__.
        super().__init__(text, answer, difficulty)

    def ask(self):
        # TODO: Display question with True/False prompt.
            print(f"[{self.difficulty.upper()}] {self.text}] (True/False)")
            return input("Your answer (True/False): ").strip().lower()
    

    def to_dict(self):
        # TODO: Add "type": "true_false".
        return {
            "type": "true-false",
            "text": self.text,
            "answer": self.answer,
            "difficulty": self.difficulty
        }
        


class FillInTheBlank(Question):
    """A fill-in-the-blank question."""

    def ask(self):
        # TODO: Display question, prompt for typed answer.
            print(f"[{self.difficulty.upper()}] {self.text}")
            return input("your answer: ").strip()
    

    def to_dict(self):
        # TODO: Add "type": "fill_blank".
        return {
            "type": "fill_blank",
            "text": self.text,
            "answer": self.answer,
            "difficulty": self.difficulty
        }
        