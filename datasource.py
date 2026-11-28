"""
CSV loading and column handling.
"""

from pathlib import Path

import pandas as pd


def load_csv(
    filename,
    delimiter=",",
    header=True,
):
    """
    Load CSV and perform basic cleanup.
    """

    if header:

        df = pd.read_csv(
            filename,
            delimiter=delimiter,
            skipinitialspace=True,
            encoding="utf-8-sig",
        )

        # Strip whitespace from column names
        df.columns = [
            str(col).strip()
            for col in df.columns
        ]

    else:

        df = pd.read_csv(
            filename,
            delimiter=delimiter,
            header=None,
            skipinitialspace=True,
            encoding="utf-8-sig",
        )

        df.columns = [
            str(i)
            for i in range(len(df.columns))
        ]

    detect_dates(df)

    return df


def detect_dates(df):
    """
    Attempt automatic date detection.
    """

    for col in df.columns:

        if not pd.api.types.is_object_dtype(df[col]):
            continue

        try:
            converted = pd.to_datetime(
                df[col],
                errors="coerce"
            )

            ratio = (
                converted.notna().sum()
                / len(converted)
            )

            if ratio > 0.9:
                df[col] = converted

        except Exception:
            pass

def resolve_column(
    df,
    column,
):
    """
    Resolve:

        date
        Date
        DATE
        0
        1

    into a real dataframe column.
    """

    try:

        idx = int(column)

        return df.columns[idx]

    except Exception:
        pass

    normalized = {
        str(c).strip().lower(): c
        for c in df.columns
    }

    key = str(column).strip().lower()

    if key in normalized:
        return normalized[key]

    raise ValueError(
        f"Unknown column '{column}'"
    )


def print_columns(df):
    """
    Display dataframe columns.
    """

    print("Columns:")
    print()

    for i, col in enumerate(df.columns):

        print(
            f"{i:3} {repr(col)}"
        )