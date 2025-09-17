import pytest
from sentiment_analyzer import SentimentAnalyzer, SentimentLabel


@pytest.fixture
def analyzer():
    return SentimentAnalyzer(neutral_threshold=0.05)


@pytest.mark.parametrize("text,expected", [
    ("I love this product!", SentimentLabel.POSITIVE),
    ("This is terrible.", SentimentLabel.NEGATIVE),
    ("The sky is blue.", SentimentLabel.NEUTRAL),
])
def test_basic_sentiments(analyzer, text, expected):
    _, label = analyzer.analyze(text)
    assert label == expected


@pytest.mark.parametrize("text,expected", [
    ("🔥🔥🔥", SentimentLabel.POSITIVE),
    ("💩", SentimentLabel.NEGATIVE),
])
def test_emojis(analyzer, text, expected):
    _, label = analyzer.analyze(text)
    assert label == expected


def test_empty_string(analyzer):
    score, label = analyzer.analyze("")
    assert score == 0.0
    assert label == SentimentLabel.NEUTRAL


def test_non_string_input(analyzer):
    with pytest.raises(TypeError):
        # noinspection PyTypeChecker
        analyzer.analyze(123)


def test_custom_threshold():
    analyzer = SentimentAnalyzer(neutral_threshold=0.5)
    _, label = analyzer.analyze("It's okay, not bad")
    # With a higher threshold, this mild positive may be neutral
    assert label in [SentimentLabel.NEUTRAL, SentimentLabel.POSITIVE]


def test_threshold_boundary(analyzer):
    analyzer.neutral_threshold = 0.0
    _, label = analyzer.analyze("meh")
    # At 0.0 threshold, even slightly positive/negative should classify away from neutral
    assert label in [SentimentLabel.NEGATIVE, SentimentLabel.POSITIVE]


def test_preprocess_replaces_emojis(analyzer):
    processed = analyzer._preprocess("🔥 is awesome")
    assert "great" in processed
