# csvplot

Plugin-based CSV plotting framework.

## Core Features

- CSV input
- Headerless CSV support
- Automatic date detection
- Column names or indexes
- plotext terminal output
- Matplotlib PNG output
- Logarithmic axes

## Commands

line
bar

## Global Options

-h, --help [PLOT]
    Show help

--help-all
    Show all help

--list-plots
    List available plot modules

## Examples

csvplot data.csv line --x time --y value

csvplot --help line

csvplot --list-plots