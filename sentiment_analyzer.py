from typing import Tuple
from enum import Enum
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

# TODO: move to constants file
_EMOJI_MAP = {
    "😀": " good",
    "😃": " good",
    "🙂": " good",
    "😍": " love",
    "👍": " good",
    "🙏": " please",
    "😢": " sad",
    "😡": " angry",
    "💩": " bad",
    "🔥": " great",
}


class SentimentLabel(str, Enum):
    NEGATIVE = "NEGATIVE"
    NEUTRAL = "NEUTRAL"
    POSITIVE = "POSITIVE"


class SentimentAnalyzer:
    """
    Simple sentiment analyzer:
    - Replaces common emojis with word tokens.
    - Uses VADER to calculate sentiment polarity.
    - Returns a (score, label) where score ∈ [-1.0, +1.0] and label is
      NEGATIVE / NEUTRAL / POSITIVE.
    """

    def __init__(self, neutral_threshold: float = 0.05):
        if not (0 <= neutral_threshold < 1):
            raise ValueError("neutral_threshold must be between 0 and 1")
        self.analyzer = SentimentIntensityAnalyzer()
        self.neutral_threshold = neutral_threshold

    @staticmethod
    def _preprocess(text: str) -> str:
        for emoji, token in _EMOJI_MAP.items():
            text = text.replace(emoji, token)
        return text

    def analyze(self, text: str) -> Tuple[float, SentimentLabel]:
        if not isinstance(text, str):
            raise TypeError("Input must be a string")

        text = text.strip()
        if not text:
            return 0.0, SentimentLabel.NEUTRAL

        processed = self._preprocess(text)
        scores = self.analyzer.polarity_scores(processed)
        compound = scores["compound"]

        if compound >= self.neutral_threshold:
            label = SentimentLabel.POSITIVE
        elif compound <= -self.neutral_threshold:
            label = SentimentLabel.NEGATIVE
        else:
            label = SentimentLabel.NEUTRAL

        return compound, label
