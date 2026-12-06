import matplotlib.pyplot as plt
import plotext as pltx
from helpers import *

PLOT_NAME = "line"

DESCRIPTION = "Line graph"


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
        "--rolling",
        type=int,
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
    
    df = sort_dataframe(df,x,args.sort_x,)

    y_cols = [
        resolve_column(df, y)
        for y in args.y.split(",")
    ]

    if args.output:

        begin_figure();

        for i, col in enumerate(y_cols):

            series = get_series(df,col,args.rolling,)
            
            style = get_series_style(i,len(y_cols),)
            
            plt.plot(
                df[x],
                series,
                label=col,
                linestyle=style["linestyle"],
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

        save_plot(args.output)

        return

    pltx.show()