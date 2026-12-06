"""
Statistical helpers.
"""

from __future__ import annotations

import numpy as np
import pandas as pd
from helpers import *

def apply_rolling_average(
    df: pd.DataFrame,
    columns: list[str],
    window: int | None,
) -> pd.DataFrame:

    if not window:
        return df

    df = df.copy()

    for col in columns:
        if pd.api.types.is_numeric_dtype(
            df[col]
        ):
            df[col] = (
                df[col]
                .rolling(window=window)
                .mean()
            )

    return df


def pearson_correlation(
    x,
    y,
) -> float:

    return np.corrcoef(
        x,
        y,
    )[0, 1]


def calculate_trendline(
    x,
    y,
):

    coeffs = np.polyfit(
        x,
        y,
        deg=1,
    )

    return np.poly1d(coeffs)


def print_correlations(
    df: pd.DataFrame,
    x_col: str,
    y_cols: list[str],
):

    info()

    for y_col in y_cols:

        r = pearson_correlation(
            df[x_col],
            df[y_col],
        )

        info(
            f"{y_col:20}"
            f" Pearson r = "
            f"{r: .3f}"
        )

    info()