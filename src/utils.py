import re
import html
import pandas as pd
import numpy as np


def clean_text(text):
    """Clean social media text."""
    if pd.isna(text):
        return ""

    text = html.unescape(str(text)).lower()

    text = re.sub(r"http\S+|www\S+", "", text)
    text = re.sub(r"@\w+", "", text)
    text = re.sub(r"#", "", text)
    text = re.sub(r"[^a-zA-Z0-9&\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()

    return text


def make_windows(arr, tgt_start, tgt_end, W=14, H=7):
    """Create input and target windows for time-series forecasting."""
    arr = np.asarray(arr, dtype=float).reshape(-1)

    X, Y, T = [], [], []

    for start in range(max(tgt_start, W), tgt_end - H + 1):
        x = arr[start-W:start]
        y = arr[start:start+H]

        X.append(x)
        Y.append(y)
        T.append(start)

    X = np.array(X).reshape(-1, W, 1)
    Y = np.array(Y)
    T = np.array(T)

    return X, Y, T