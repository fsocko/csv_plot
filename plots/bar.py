import matplotlib.pyplot as plt
import plotext as pltx
from helpers import *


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
    
    parser.add_argument(
        "--group",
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
    
    df = sort_dataframe(
    df,
    x,
    args.sort_x,
    )

    y_cols = [
        resolve_column(df, y)
        for y in args.y.split(",")
    ]
    
    group_col = None

# Grouped bars
    if args.group:
        group_col = resolve_column(
            df,
            args.group,
        )

    if args.output:
        begin_figure()

    if group_col:

        if len(y_cols) != 1:
            raise ValueError(
                "--group currently requires exactly one Y column"
            )

        pivot = df.pivot(
            index=x,
            columns=group_col,
            values=y_cols[0],
        )
        
        # Pivot sorting
        if args.sort_x == "asc":
            pivot = pivot.sort_index(
                ascending=True,
            )
        elif args.sort_x == "desc":
            pivot = pivot.sort_index(
                ascending=False,
            )

        pivot.plot(
            kind="bar",
            ax=plt.gca(),
            alpha=0.7,
            edgecolor="black",
            linewidth=1,
        )
        
        ax = plt.gca()
    
        for i, container in enumerate(ax.containers):
            style = get_series_style(i,len(ax.containers),)

            for bar in container:
                bar.set_hatch(style["hatch"])

        plt.xlabel(prettify(x))
        plt.ylabel(prettify(y_cols[0]))

        plt.title(
            args.title
            or f"{prettify(y_cols[0])} by {prettify(group_col)}"
        )

        plt.grid(
            True,
            alpha=0.3,
        )

        configure_legend()
        finish_layout()

# Simple Bars
    else: 
        for i, col in enumerate(y_cols):

            series = get_series(
                df,
                col,
            )
            
            style = get_series_style(i,len(y_cols),)

            bars = plt.bar(
                df[x],
                series,
                label=col,
                alpha=0.7,
                edgecolor="black",
                linewidth=1,
            )
            
            for bar in bars:
                bar.set_hatch(
                style["hatch"]
            )

        if args.log_y:
            plt.yscale("log")

        configure_plot(
            args,
            df,
            x,
            y_cols,
        )

    save_plot(args.output)

    return

##PLOTEX Terminal output path todo at some other time
    pltx.clear_figure()

    for col in y_cols:

        pltx.bar(
            df[x],
            df[col],
            label=col,
        )

    pltx.show()