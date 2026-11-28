import argparse
from pathlib import Path
from datasource import (load_csv, resolve_column)
from plots import (discover_plugins)
from datasource import print_columns

HELP_DIR = (Path(__file__).parent/ "help")


def show_main_help():
    helpfile = HELP_DIR / "main.md"

    print(
        helpfile.read_text(
            encoding="utf-8"
        )
    )

def show_plot_help(name):
    helpfile = (HELP_DIR/ f"{name}.md")

    if not helpfile.exists():
        print(f"Unknown plot type: {name}")
    print()

    print("Available plots:")

    for plot in discover_plugins():
        print(f"  {plot}")

    print(helpfile.read_text(encoding="utf-8"))


def show_help_all():
    show_main_help()
    print()

    for helpfile in sorted(HELP_DIR.glob("*.md")):
        if helpfile.stem == "main":
            continue
        print()

        print("=" * 60)
        print(helpfile.stem.upper())
        print("=" * 60)
        print()
        print(helpfile.read_text(encoding="utf-8"))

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

    args, remaining = (
        parser.parse_known_args()
    )
    
    if args.help_all:
        show_help_all()
        return

    if args.list_plots:
        for name, mod in plugins.items():
            print(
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

        print(
            "Available plots:"
        )

        for p in plugins:
            print(f"  {p}")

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