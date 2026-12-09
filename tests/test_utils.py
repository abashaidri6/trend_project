import numpy as np

from src.utils import clean_text, make_windows


def test_removes_url_and_mention():
    assert clean_text(
        "hi @bob see http://x.com/a now"
    ) == "hi see now"


def test_keeps_hashtag_word():
    assert clean_text("#python rocks") == "python rocks"


def test_html_entities():
    assert clean_text("fish &amp; chips") == "fish & chips"


def test_windows_shapes():
    arr = np.arange(40, dtype=float)

    X, Y, T = make_windows(
        arr, 0, 40, W=14, H=7
    )

    assert X.shape[1] == 14
    assert Y.shape[1] == 7


def test_no_future_leakage():
    arr = np.arange(60, dtype=float)

    X, Y, T = make_windows(
        arr, tgt_start=40, tgt_end=60, W=14, H=7
    )

    assert T.min() >= 40

    assert (
    X[:, -1, 0] < Y[:, 0]
).all()