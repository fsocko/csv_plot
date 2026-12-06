import sys
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from pathlib import Path
import matplotlib.pyplot as plt
from plot_styles import *


def apply_rolling(df, cols, window):
    if not window: return df
    for c in cols:
        df[c]=df[c].rolling(window).mean()
    return df

def get_series(
    df,
    column,
    rolling=None,
):
    """
    Get a dataframe column with optional transformations.
    """

    series = df[column]

    if rolling:
        series = (
            series
            .rolling(rolling)
            .mean()
        )

    return series


def is_datetime_column(df, column):
    return pd.api.types.is_datetime64_any_dtype(
        df[column]
    )
    
def prettify(name):
    return (
        str(name)
        .replace("_", " ")
        .title()
    )
    
def configure_datetime_axis(df, x):
    """
    Configure a datetime X axis if appropriate.
    """

    if not pd.api.types.is_datetime64_any_dtype(df[x]):
        return

    ax = plt.gca()

    locator = mdates.AutoDateLocator()

    ax.xaxis.set_major_locator(locator)

    ax.xaxis.set_major_formatter(
        mdates.ConciseDateFormatter(locator)
    )

    plt.xticks(
        rotation=45,
        ha="right"
    )
    
def configure_plot(
    args,
    df,
    x,
    y_cols,
):
    """
    Apply common plot formatting.
    """

    configure_datetime_axis(df, x)

    plt.xlabel(
        prettify(x)
    )

    if len(y_cols) == 1:
        plt.ylabel(
            prettify(y_cols[0])
        )
    else:
        plt.ylabel("Value")

    if args.title:
        plt.title(args.title)
    else:
        plt.title(
            f"{prettify(', '.join(y_cols))} vs {prettify(x)}"
        )

    plt.grid(
        True,
        alpha=0.3,
    )

    configure_legend()
    finish_layout()


def begin_figure():
    plt.figure(figsize=(10, 6))


def sort_dataframe(
    df,
    column,
    order,
):
    """
    Sort dataframe by a column.
    """

    if order == "none":
        return df

    return df.sort_values(
        column,
        ascending=(order == "asc"),
    )

def configure_legend():
    """
    Position legend outside plotting area.
    """

    ax = plt.gca()

    ax.legend(
        loc="upper left",
        bbox_to_anchor=(1.02, 1.0),
        borderaxespad=0,
    )


def finish_layout():
    """
    Final layout adjustments.
    """

    plt.tight_layout(
        rect=(0, 0, 0.85, 1)
    )
    
    

def info(*args, **kwargs):
    """
    Human-readable status messages - send human output to system.err, send output path to stdout
    """
    print(
        *args,
        file=sys.stderr,
        **kwargs,
    )

def save_plot(output):

    output_path = Path(output)

    output_path.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    plt.savefig(
    output_path,
    bbox_inches="tight",
    )   

    plt.close()

    print(output_path.resolve())