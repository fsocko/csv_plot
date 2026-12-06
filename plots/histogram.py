import matplotlib.pyplot as plt
import plotext as pltx

from helpers import *


PLOT_NAME = "histogram"

DESCRIPTION = "Histogram"


def register_arguments(parser):

    parser.add_argument(
        "--title",
    )

    parser.add_argument(
        "--x",
        required=True,
    )

    parser.add_argument(
        "--bins",
        type=int,
        default=20,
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

    if args.output:

        begin_figure()
        
        if args.bins < 1:
          raise ValueError(
          "--bins must be greater than zero"
          )

        plt.hist(
            df[x].dropna(),
            bins=args.bins,
            edgecolor="black",
            linewidth=1,
        )

        plt.xlabel(
            prettify(x)
        )

        plt.ylabel(
            "Count"
        )

        if args.title:

            plt.title(
                args.title
            )

        else:

            plt.title(
                f"Histogram of {prettify(x)}"
            )

        plt.grid(
            True,
            alpha=0.3,
        )

        finish_layout()

        save_plot(
            args.output
        )

        return

    pltx.clear_figure()

    values = (
        df[x]
        .dropna()
        .tolist()
    )

    pltx.hist(
        values,
        bins=args.bins,
    )

    pltx.show()
