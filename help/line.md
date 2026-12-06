# Line Graph

Plot one X series against one or more Y series.

## Example

```bash
csvplot data.csv line \
    --x timestamp \
    --y cpu,memory
```

## Options

--title

Custom graph title

--x
    X axis column

--y
    Comma-separated Y columns

--rolling
    Rolling average window size

--log-x
    Logarithmic X axis

--log-y
    Logarithmic Y axis

--sort-x
    Sort by X axis

--output
    Save PNG instead of plotext output