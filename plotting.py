"""
Plot rendering.
"""

from __future__ import annotations

import matplotlib.pyplot as plt
import plotext as pltx

from analysis import (
    calculate_trendline,
)


def apply_log_axes(
    log_x: bool,
    log_y: bool,
):

    if log_x:
        plt.xscale("log")

    if log_y:
        plt.yscale("log")


def line_plot(
    df,
    x,
    y_cols,
    output=None,
    log_x=False,
    log_y=False,
):

    if output:

        for y in y_cols:

            plt.plot(
                df[x],
                df[y],
                label=y,
            )

        apply_log_axes(
            log_x,
            log_y,
        )

        plt.legend()
        plt.tight_layout()
        plt.savefig(output)

        return

    pltx.clear_figure()

    for y in y_cols:

        pltx.plot(
            df[x],
            df[y],
            label=y,
        )

    pltx.show()