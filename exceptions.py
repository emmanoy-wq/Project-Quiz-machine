"""
Custom exceptions for the Quiz Game Engine.
"""


class InvalidQuestionFormatError(Exception):
    def __init__(self, message="Question entry is missing required fields or has invalid format."):
        super().__init__(message)
    """Raised when a question has missing or invalid fields."""
    


class EmptyQuizError(Exception):
    def __init__(self, message="Quiz cannot be started with no questions."):
        super().__init__(message)
    """Raised when attempting to start a quiz with no questions."""
    


class DuplicatePlayerError(Exception):
    def __init__(self, message="Player name already exists in the current session."):
        super().__init__(message)
    """Raised when a player name already exists in the current session."""
    
