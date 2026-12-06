import argparse
from pathlib import Path
from datasource import (load_csv, resolve_column)
from plots import (discover_plugins)
from datasource import print_columns
from helpers import *

HELP_DIR = (Path(__file__).parent/ "help")


def show_main_help():
    helpfile = HELP_DIR / "main.md"

    info(
        helpfile.read_text(
            encoding="utf-8"
        )
    )

def show_plot_help(name):
    helpfile = (HELP_DIR/ f"{name}.md")

    if not helpfile.exists():
        info(f"Unknown plot type: {name}")
    info()

    info("Available plots:")

    for plot in discover_plugins():
        info(f"  {plot}")

    info(helpfile.read_text(encoding="utf-8"))


def show_help_all():
    show_main_help()
    info()

    for helpfile in sorted(HELP_DIR.glob("*.md")):
        if helpfile.stem == "main":
            continue
        info()

        info("=" * 60)
        info(helpfile.stem.upper())
        info("=" * 60)
        info()
        info(helpfile.read_text(encoding="utf-8"))

def main():
    
    plugins = (
        discover_plugins()
    )

    parser = argparse.ArgumentParser(
        add_help=False
    )
    
    parser.add_argument(
        "-h",
        "--help",
        nargs="?",
        const="main",
        metavar="PLOT",
    )
    
    parser.add_argument(
        "--help-all",
        action="store_true",
    )

    parser.add_argument(
        "csvfile",
        nargs="?",
    )

    parser.add_argument(
        "plot",
        nargs="?",
    )

    parser.add_argument(
        "--list-plots",
        action="store_true",
    )

    parser.add_argument(
        "--output",
    )

    parser.add_argument(
        "--delimiter",
        default=",",
    )

    parser.add_argument(
        "--log-x",
        action="store_true",
    )

    parser.add_argument(
        "--log-y",
        action="store_true",
    )
    
    parser.add_argument(
        "--sort-x",
        choices=[
            "none",
            "asc",
            "desc",
        ],
        default="none",
    )

    args, remaining = (
        parser.parse_known_args()
    )
    
    if args.help_all:
        show_help_all()
        return

    if args.list_plots:
        for name, mod in plugins.items():
            info(
                f"{name:10}"
                f"{mod.DESCRIPTION}"
            )

        return

    if args.help:
        if args.help == "main":
            show_main_help()
            return

        show_plot_help(args.help)
        return

    if args.plot not in plugins:

        info(
            "Available plots:"
        )

        for p in plugins:
            info(f"  {p}")

        return

    plugin = plugins[
        args.plot
    ]

    plot_parser = (
        argparse.ArgumentParser()
    )

    plugin.register_arguments(
        plot_parser
    )

    plot_args = (
        plot_parser.parse_args(
            remaining
        )
    )

    for k, v in vars(args).items():
        setattr(
            plot_args,
            k,
            v,
        )

    df = load_csv(
        args.csvfile,
        args.delimiter,
    )
    
    print_columns(df)

    plugin.run(
        plot_args,
        df,
        resolve_column,
    )