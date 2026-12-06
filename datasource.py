"""
CSV loading and column handling.
"""
import pandas as pd
from helpers import *


def load_csv(
    filename,
    delimiter=",",
    header=True,
):
    """
    Load CSV and perform basic cleanup.
    """

    try:

        if header:

            df = pd.read_csv(
                filename,
                delimiter=delimiter,
                skipinitialspace=True,
                encoding="utf-8-sig",
            )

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

    except FileNotFoundError:

        info(
            f"ERROR: CSV file not found: {filename}"
        )

        raise SystemExit(1)

    detect_dates(df)

    return df


def detect_dates(df):
    """
    Attempt automatic date detection.

    Only try date parsing on columns that appear
    to contain date-like values.
    """

    for col in df.columns:

        if not pd.api.types.is_object_dtype(df[col]):
            continue

        sample = (
            df[col]
            .dropna()
            .astype(str)
            .head(10)
        )

        if len(sample) == 0:
            continue

        if not sample.str.contains(
            r"[-/:]",
            regex=True,
        ).any():
            continue

        try:

            converted = pd.to_datetime(
                df[col],
                errors="coerce",
            )

            ratio = (
                converted.notna().sum()
                / len(converted)
            )

            if ratio > 0.9:

                info(
                    f"[dates] Detected datetime column: {col}"
                )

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

    info("Columns:")
    info()

    for i, col in enumerate(df.columns):

        info(
            f"{i:3} {repr(col)}"
        )