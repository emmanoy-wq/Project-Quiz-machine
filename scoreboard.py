"""
ScoreBoard class for the Quiz Game Engine.
"""

import json
import logging
import os
from datetime import datetime

logger = logging.getLogger("QuizEngine")


class ScoreBoard:
    """Records and ranks player scores with file persistence."""

    def __init__(self, data_file="data/scores.json"):
        self.scores = []
        self.data_file = data_file
        self.load()

        # TODO: Call self.load()

    def add_score(self, player, score, total):
        """Record a new score entry."""
        # TODO: Validate player name non-empty.
        if not player:
            logger.warning("attempted to add score with empty player name.")
            return
        # TODO: Create entry dict with player, score, total, percentage, date.
        entry = {
            "player": player,
            "score": score,
            "total": total,
            "percentage": (score / total * 100) if total > 0 else 0,
            "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        # TODO: Append and log.
        self.scores.append(entry)
        logger.info(f"Score added for {player}: {score}/{total}")

    def top_n(self, n=5):
        """Return top N scores sorted by percentage descending."""
        # TODO: Use sorted() with a lambda key.
        return sorted(self.scores, key=lambda x: x["percentage"], reverse=True)[:n]

    def display(self):
        """Print the full scoreboard formatted."""
        # TODO: Print header and each entry aligned.
        print("\n" + "=" * 60)
        print("Scoreboard")
        print("=" * 60)
        for entry in self.scores:
            print(f"{entry['player']:<20} - {entry['score']}/{entry['total']} ({entry['percentage']:.2f}%) on {entry['date']}")

    def save(self):
        # TODO: Write self.scores to JSON.
        with open(self.data_file, "w") as f:
            json.dump(self.scores, f)

    def load(self):
        # TODO: Read from JSON, handle missing file.
        if os.path.exists(self.data_file):
            with open(self.data_file, "r") as f:
                self.scores = json.load(f)
        else:
            self.scores = []