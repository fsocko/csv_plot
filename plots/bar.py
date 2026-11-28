import matplotlib.pyplot as plt
import plotext as pltx
from helpers import configure_plot
from helpers import begin_figure


PLOT_NAME = "bar"

DESCRIPTION = "Bar graph"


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

        begin_figure();

        for col in y_cols:

            plt.bar(
                df[x],
                df[col],
                label=col,
                alpha=0.7,
            )

        if args.log_y:
            plt.yscale("log")

        configure_plot(
            args,
            df,
            x,
            y_cols,
        )

        plt.savefig(args.output)

        plt.close()

        print(
            f"Saved {args.output}"
        )

    return

    pltx.clear_figure()

    for col in y_cols:

        pltx.bar(
            df[x],
            df[col],
            label=col,
        )

    pltx.show()