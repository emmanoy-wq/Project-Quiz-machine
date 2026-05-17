"""
Question classes for the Quiz Game Engine.
"""

import logging
from exceptions import InvalidQuestionFormatError

logger = logging.getLogger("QuizEngine")


class Question:
    """Base class for all question types."""

    VALID_DIFFICULTIES = ("easy", "medium", "hard")

    def __init__(self, text, answer, difficulty="medium"):
        # Validate first
        if not text or not answer:
            raise InvalidQuestionFormatError("Question text and answer cannot be empty.")

        if difficulty not in self.VALID_DIFFICULTIES:
            raise InvalidQuestionFormatError(
                f"Difficulty must be one of {self.VALID_DIFFICULTIES}."
            )

        # Assign after validation
        self.text = text
        self.answer = str(answer).lower()  
        self.difficulty = difficulty

    def ask(self):
        """Display the question and return user response."""
        print(f"[{self.difficulty.upper()}] {self.text}")
        return input("Your answer: ").strip()

    def check_answer(self, response):
        """Return True if response matches the correct answer."""
        try:
            return response.strip().lower() == self.answer
        except Exception as e:
            logger.error(f"Error checking answer: {e}")
            return False

    def __str__(self):
        return f"[{self.difficulty.upper()}] {self.text}"

    def to_dict(self):
        return {
            "type": "base",
            "text": self.text,
            "answer": self.answer,
            "difficulty": self.difficulty
        }


# -------------------------
# Multiple Choice
# -------------------------
class MultipleChoice(Question):
    """A multiple-choice question with lettered options."""

    def __init__(self, text, answer, options, difficulty="medium"):
        if not isinstance(options, list) or len(options) < 2:
            raise InvalidQuestionFormatError(
                "Multiple choice questions must have at least 2 options."
            )

        super().__init__(text, answer, difficulty)
        self.options = options

    def ask(self):
        print(f"[{self.difficulty.upper()}] {self.text}")

        # Print options cleanly (no duplication)
        for option in self.options:
            print(option)

        return input("Your answer (A, B, C...): ").strip().upper()

    def to_dict(self):
        return {
            "type": "multiple_choice",
            "text": self.text,
            "answer": self.answer,
            "difficulty": self.difficulty,
            "options": self.options
        }


# -------------------------
# True / False
# -------------------------
class TrueFalse(Question):
    """A True/False question."""

    def __init__(self, text, answer, difficulty="medium"):
        if answer.lower() not in ("true", "false"):
            raise InvalidQuestionFormatError(
                "True/False answer must be 'true' or 'false'."
            )

        super().__init__(text, answer, difficulty)

    def ask(self):
        print(f"[{self.difficulty.upper()}] {self.text} (True/False)")
        return input("Your answer (True/False): ").strip().lower()

    def to_dict(self):
        return {
            "type": "true_false",  # FIXED (was wrong before)
            "text": self.text,
            "answer": self.answer,
            "difficulty": self.difficulty
        }


# -------------------------
# Fill in the Blank
# -------------------------
class FillInTheBlank(Question):
    """A fill-in-the-blank question."""

    def ask(self):
        print(f"[{self.difficulty.upper()}] {self.text}")
        return input("Your answer: ").strip()

    def to_dict(self):
        return {
            "type": "fill_blank",
            "text": self.text,
            "answer": self.answer,
            "difficulty": self.difficulty
        }