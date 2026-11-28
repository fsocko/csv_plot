# csvplot

CSV plotting and analysis utility.

Planned Features: line, scatter, xy, bar, hist, barline, corr, matrix, filtering, rolling averages, trendlines, Pearson correlation, log axes, date auto-detection.


# Current Status

## Working
### Framework

- Plugin discovery via `plots/__init__.py`
- Dynamic loading of plot modules
- Plot-specific help files
- GNU-style help system
- `--help`
- `-h`
- `--help <plot>`
- `-h <plot>`
- `--help-all`
- `--list-plots`

### CSV Import

- CSV loading
- Name-based column selection
- Automatic whitespace trimming in column names
- Debug column listing


```bash
$ py csvplot.py example_csv/sales.csv line     --x date     --y revenue,profit     --output output/revenue_profit.png
```

### Matplotlib Backend

- Line graph generation
- Multiple Y-series
- PNG output

### Plugin Architecture

Current plugins:

```text
line
bar
```

Help:

```bash
py csvplot.py -h line
py csvplot.py -h bar
```

---

## Broken

### Plotext Backend

Current implementation was written against an older Plotext API.

Error:

```python
pltx.clear_figure()
```

does not exist in Plotext 6.1.0.

Investigation shows:

```python
pltx.figure
```

is now a figure object and the API appears significantly different.

Status:

```text
Not currently usable.
```

---

## Missing Features

### Plot Types

Planned:

```text
scatter
xy
barline
hist
corr
matrix
heatmap
```

### Analysis

Planned:

```text
trendline
correlation coefficients
rolling averages
summary statistics
filters
```

### Data Handling
Examples:

```bash
--filter "rpm > 2200"

--filter "altitude > 5000"
```

### Axis Options

Planned:

```text
--log-x
--log-y
--log-xy
```

(Current CLI support exists but backend support needs testing.)

### Rendering

Planned:

```text
matplotlib backend
TODO: plotext backend
```


# Notes For Tomorrow

## IMPORTANT

Investigate Plotext 6.1 API.

Things discovered:

```python
import plotext as pltx

type(pltx.figure)
```

returns:

```python
plotext._plotter.plot.plot_class
```

Useful methods:

```python
pltx.figure.bar
pltx.figure.hist
pltx.figure.signal
pltx.figure.show
pltx.figure.clear
```

Suspicion:

```python
signal()
```

may be the modern equivalent of:

```python
plot(x, y)
```

Need to inspect:

```python
help(pltx.figure.signal)
```

and

```python
import inspect

inspect.signature(
	    pltx.figure.signal
)
```

- Continue development using matplotlib.
- Treat Plotext backend as experimental until API is understood.
