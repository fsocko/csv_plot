# csvplot

Plugin-based CSV plotting framework.

## Core Features

- CSV input
- Automatic date detection
- Column names or indexes
- Matplotlib PNG output
- Logarithmic axes
- Rolling averages
- Optional X-axis sorting
- Grouped bar charts

## Commands

- line
- bar
- scatter

## Global Options

-h, --help [PLOT]

 Show help

--help-all

 Show all help

--list-plots

 List available plot modules

--sort-x {none,asc,desc}

 Sort input data by the selected X column

## Examples

```bash
csvplot data.csv line \
 --x time \
 --y value
```

```bash
csvplot data.csv line \
 --x timestamp \
 --y cpu,memory \
 --sort-x asc
```

```bash
csvplot sales.csv bar \
 --x month \
 --y revenue \
 --group department
```

```bash
csvplot --help line
```

```bash
csvplot --list-plots
```