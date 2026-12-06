import matplotlib.pyplot as plt
import plotext as pltx

from helpers import *
from plot_styles import *


PLOT_NAME = "scatter"

DESCRIPTION = "Scatter graph"


def register_arguments(parser):

    parser.add_argument(
        "--title",
    )

    parser.add_argument(
        "--x",
        required=True,
    )

    parser.add_argument(
        "--y",
        required=True,
    )


def run(
    args,
    df,
    resolve_column,
):

    x = resolve_column(
        df,
        args.x,
    )

    y_cols = [
        resolve_column(df, y)
        for y in args.y.split(",")
    ]

    if args.output:

        begin_figure()

        for i, col in enumerate(y_cols):

            style = get_series_style(i,len(y_cols),)

            plt.scatter(
                df[x],
                df[col],
                label=col,
                marker=style["marker"],
            )

        if args.log_x:
            plt.xscale("log")

        if args.log_y:
            plt.yscale("log")

        configure_plot(
            args,
            df,
            x,
            y_cols,
        )

        save_plot(
            args.output,
        )

        return

    pltx.clear_figure()

    for col in y_cols:

        pltx.scatter(
            df[x],
            df[col],
            label=col,
        )

    pltx.show()