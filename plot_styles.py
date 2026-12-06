LINE_STYLES = [
    "-",
    "--",
    "-.",
    ":",
]

MARKERS = [
    "o",
    "s",
    "^",
    "D",
    "x",
    "+",
    "*",
    "v",
]

HATCHES = [
    "/",
    "\\",
    "x",
    ".",
    "-",
    "+",
    "o",
    "*",
]


def get_series_style(
    index,
    series_count,
):
    """
    Return visual styling for a series as a dictionary. The plot selects appropriate style.
    """

    if series_count < 3:

        return {
            "linestyle": "-",
            "marker": None,
            "hatch": None,
        }

    return {
        "linestyle": LINE_STYLES[
            index % len(LINE_STYLES)
        ],
        "marker": MARKERS[
            index % len(MARKERS)
        ],
        "hatch": HATCHES[
            index % len(HATCHES)
        ],
    }